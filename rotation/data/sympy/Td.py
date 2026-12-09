# Td (T_d): data/json/Td.json as a Python dict of SymPy values.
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
                'irreps': ['T2'],
                'kind': 'polar',
                'name': 'p_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['T2'],
                'kind': 'polar',
                'name': 'p_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['T2'],
                'kind': 'polar',
                'name': 'p_z',
                'poly': {'0,0,1': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 2,
                'irreps': ['E'],
                'kind': 'polar',
                'name': 'd_z2',
                'poly': {'0,0,2': Rational(2,1), '0,2,0': Rational(-1,1), '2,0,0': Rational(-1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['E'],
                'kind': 'polar',
                'name': 'd_x2-y2',
                'poly': {'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['T2'],
                'kind': 'polar',
                'name': 'd_xy',
                'poly': {'1,1,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['T2'],
                'kind': 'polar',
                'name': 'd_yz',
                'poly': {'0,1,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['T2'],
                'kind': 'polar',
                'name': 'd_zx',
                'poly': {'1,0,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 3,
                'irreps': ['T2'],
                'kind': 'polar',
                'name': 'f_z3',
                'poly': {'0,0,3': Rational(2,1), '0,2,1': Rational(-3,1), '2,0,1': Rational(-3,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['T1', 'T2'],
                'kind': 'polar',
                'name': 'f_xz2',
                'poly': {'1,0,2': Rational(4,1), '1,2,0': Rational(-1,1), '3,0,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['T1', 'T2'],
                'kind': 'polar',
                'name': 'f_yz2',
                'poly': {'0,1,2': Rational(4,1), '0,3,0': Rational(-1,1), '2,1,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['T1'],
                'kind': 'polar',
                'name': 'f_z(x2-y2)',
                'poly': {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['A1'],
                'kind': 'polar',
                'name': 'f_xyz',
                'poly': {'1,1,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['T1', 'T2'],
                'kind': 'polar',
                'name': 'f_x(x2-3y2)',
                'poly': {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['T1', 'T2'],
                'kind': 'polar',
                'name': 'f_y(3x2-y2)',
                'poly': {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 1,
                'irreps': ['T1'],
                'kind': 'axial',
                'name': 'R_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': True,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['T1'],
                'kind': 'axial',
                'name': 'R_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': True,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['T1'],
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
                        'basis': [{'1,0,0': Rational(1,1)}, {'0,1,0': Rational(1,1)}, {'0,0,1': Rational(1,1)}],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'polar-1',
                'kind': 'polar',
                'multiplicities': {'T2': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,0,2': Rational(1,1), '0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'0,0,2': Rational(-1,1), '2,0,0': Rational(1,1)},
                            {'0,0,2': Rational(-1,1), '0,2,0': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'1,1,0': Rational(1,1)}, {'1,0,1': Rational(1,1)}, {'0,1,1': Rational(1,1)}],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'polar-2',
                'kind': 'polar',
                'multiplicities': {'A1': 1, 'E': 1, 'T2': 1},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [{'1,1,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'0,1,2': Rational(-1,1), '2,1,0': Rational(1,1)},
                            {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                            {'1,0,2': Rational(-1,1), '1,2,0': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'3,0,0': Rational(1,1)},
                            {'0,1,2': Rational(1,1), '2,1,0': Rational(1,1)},
                            {'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)},
                            {'1,0,2': Rational(1,1), '1,2,0': Rational(1,1)},
                            {'0,3,0': Rational(1,1)},
                            {'0,0,3': Rational(1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 2
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'polar-3',
                'kind': 'polar',
                'multiplicities': {'A1': 1, 'T1': 1, 'T2': 2},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'0,0,4': Rational(1,1), '0,4,0': Rational(1,1), '4,0,0': Rational(1,1)},
                            {'0,2,2': Rational(1,1), '2,0,2': Rational(1,1), '2,2,0': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'0,0,4': Rational(-1,1), '4,0,0': Rational(1,1)},
                            {'0,2,2': Rational(-1,1), '2,2,0': Rational(1,1)},
                            {'0,2,2': Rational(-1,1), '2,0,2': Rational(1,1)},
                            {'0,0,4': Rational(-1,1), '0,4,0': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'E',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'1,3,0': Rational(-1,1), '3,1,0': Rational(1,1)},
                            {'1,0,3': Rational(-1,1), '3,0,1': Rational(1,1)},
                            {'0,1,3': Rational(-1,1), '0,3,1': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'1,3,0': Rational(1,1), '3,1,0': Rational(1,1)},
                            {'1,0,3': Rational(1,1), '3,0,1': Rational(1,1)},
                            {'2,1,1': Rational(1,1)},
                            {'1,2,1': Rational(1,1)},
                            {'1,1,2': Rational(1,1)},
                            {'0,1,3': Rational(1,1), '0,3,1': Rational(1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 2
                    }
                ],
                'dim': 15,
                'harmonic_dim': 9,
                'id': 'polar-4',
                'kind': 'polar',
                'multiplicities': {'A1': 2, 'E': 2, 'T1': 1, 'T2': 2},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [{'1,0,0': Rational(1,1)}, {'0,1,0': Rational(1,1)}, {'0,0,1': Rational(1,1)}],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'axial-1',
                'kind': 'axial',
                'multiplicities': {'T1': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,0,2': Rational(1,1), '0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'0,0,2': Rational(-1,1), '2,0,0': Rational(1,1)},
                            {'0,0,2': Rational(-1,1), '0,2,0': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'1,1,0': Rational(1,1)}, {'1,0,1': Rational(1,1)}, {'0,1,1': Rational(1,1)}],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'axial-2',
                'kind': 'axial',
                'multiplicities': {'A2': 1, 'E': 1, 'T1': 1},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [{'1,1,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'3,0,0': Rational(1,1)},
                            {'0,1,2': Rational(1,1), '2,1,0': Rational(1,1)},
                            {'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)},
                            {'1,0,2': Rational(1,1), '1,2,0': Rational(1,1)},
                            {'0,3,0': Rational(1,1)},
                            {'0,0,3': Rational(1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'0,1,2': Rational(-1,1), '2,1,0': Rational(1,1)},
                            {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                            {'1,0,2': Rational(-1,1), '1,2,0': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 1
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'axial-3',
                'kind': 'axial',
                'multiplicities': {'A2': 1, 'T1': 2, 'T2': 1},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': Rational(1,1), '33': Rational(1,1)},
                            {'12': Rational(1,1), '13': Rational(1,1), '23': Rational(1,1)},
                            {'44': Rational(1,1), '55': Rational(1,1), '66': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '33': Rational(-1,1)},
                            {'12': Rational(1,1), '23': Rational(-1,1)},
                            {'13': Rational(1,1), '23': Rational(-1,1)},
                            {'22': Rational(1,1), '33': Rational(-1,1)},
                            {'44': Rational(1,1), '66': Rational(-1,1)},
                            {'55': Rational(1,1), '66': Rational(-1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'E',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'15': Rational(1,1), '35': Rational(-1,1)},
                            {'16': Rational(1,1), '26': Rational(-1,1)},
                            {'24': Rational(1,1), '34': Rational(-1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1)},
                            {'15': Rational(1,1), '35': Rational(1,1)},
                            {'16': Rational(1,1), '26': Rational(1,1)},
                            {'24': Rational(1,1), '34': Rational(1,1)},
                            {'25': Rational(1,1)},
                            {'36': Rational(1,1)},
                            {'45': Rational(1,1)},
                            {'46': Rational(1,1)},
                            {'56': Rational(1,1)}
                        ],
                        'dim': 9,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 3
                    }
                ],
                'dim': 21,
                'id': 'elastic',
                'kind': 'polar',
                'multiplicities': {'A1': 3, 'E': 3, 'T1': 1, 'T2': 3},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [{'14': Rational(1,1), '25': Rational(1,1), '36': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '36': Rational(-1,1)},
                            {'25': Rational(1,1), '36': Rational(-1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'12': Rational(1,1), '13': Rational(-1,1)},
                            {'15': Rational(1,1), '24': Rational(-1,1)},
                            {'16': Rational(1,1), '34': Rational(-1,1)},
                            {'21': Rational(1,1), '23': Rational(-1,1)},
                            {'26': Rational(1,1), '35': Rational(-1,1)},
                            {'31': Rational(1,1), '32': Rational(-1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1)},
                            {'12': Rational(1,1), '13': Rational(1,1)},
                            {'15': Rational(1,1), '24': Rational(1,1)},
                            {'16': Rational(1,1), '34': Rational(1,1)},
                            {'21': Rational(1,1), '23': Rational(1,1)},
                            {'22': Rational(1,1)},
                            {'26': Rational(1,1), '35': Rational(1,1)},
                            {'31': Rational(1,1), '32': Rational(1,1)},
                            {'33': Rational(1,1)}
                        ],
                        'dim': 9,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 3
                    }
                ],
                'dim': 18,
                'id': 'piezoelectric',
                'kind': 'polar',
                'multiplicities': {'A1': 1, 'E': 1, 'T1': 2, 'T2': 3},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [{'41': Rational(1,1), '52': Rational(1,1), '63': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'41': Rational(1,1), '63': Rational(-1,1)},
                            {'52': Rational(1,1), '63': Rational(-1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'E',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1)},
                            {'12': Rational(1,1), '32': Rational(1,1)},
                            {'13': Rational(1,1), '23': Rational(1,1)},
                            {'21': Rational(1,1), '31': Rational(1,1)},
                            {'22': Rational(1,1)},
                            {'33': Rational(1,1)},
                            {'42': Rational(1,1), '51': Rational(1,1)},
                            {'43': Rational(1,1), '61': Rational(1,1)},
                            {'53': Rational(1,1), '62': Rational(1,1)}
                        ],
                        'dim': 9,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'12': Rational(1,1), '32': Rational(-1,1)},
                            {'13': Rational(1,1), '23': Rational(-1,1)},
                            {'21': Rational(1,1), '31': Rational(-1,1)},
                            {'42': Rational(1,1), '51': Rational(-1,1)},
                            {'43': Rational(1,1), '61': Rational(-1,1)},
                            {'53': Rational(1,1), '62': Rational(-1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 2
                    }
                ],
                'dim': 18,
                'id': 'electrogyration',
                'kind': 'axial',
                'multiplicities': {'A2': 1, 'E': 1, 'T1': 3, 'T2': 2},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': Rational(1,1), '33': Rational(1,1)},
                            {
                                '12': Rational(1,1),
                                '13': Rational(1,1),
                                '21': Rational(1,1),
                                '23': Rational(1,1),
                                '31': Rational(1,1),
                                '32': Rational(1,1)
                            },
                            {'44': Rational(1,1), '55': Rational(1,1), '66': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {
                                '12': Rational(1,1),
                                '13': Rational(-1,1),
                                '21': Rational(-1,1),
                                '23': Rational(1,1),
                                '31': Rational(1,1),
                                '32': Rational(-1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '33': Rational(-1,1)},
                            {'12': Rational(1,1), '31': Rational(-1,1)},
                            {'13': Rational(1,1), '32': Rational(-1,1)},
                            {'21': Rational(1,1), '32': Rational(-1,1)},
                            {'22': Rational(1,1), '33': Rational(-1,1)},
                            {'23': Rational(1,1), '31': Rational(-1,1)},
                            {'44': Rational(1,1), '66': Rational(-1,1)},
                            {'55': Rational(1,1), '66': Rational(-1,1)}
                        ],
                        'dim': 8,
                        'field': 'Q',
                        'irrep': 'E',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {'15': Rational(1,1), '35': Rational(-1,1)},
                            {'16': Rational(1,1), '26': Rational(-1,1)},
                            {'24': Rational(1,1), '34': Rational(-1,1)},
                            {'42': Rational(1,1), '43': Rational(-1,1)},
                            {'45': Rational(1,1), '54': Rational(-1,1)},
                            {'46': Rational(1,1), '64': Rational(-1,1)},
                            {'51': Rational(1,1), '53': Rational(-1,1)},
                            {'56': Rational(1,1), '65': Rational(-1,1)},
                            {'61': Rational(1,1), '62': Rational(-1,1)}
                        ],
                        'dim': 9,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1)},
                            {'15': Rational(1,1), '35': Rational(1,1)},
                            {'16': Rational(1,1), '26': Rational(1,1)},
                            {'24': Rational(1,1), '34': Rational(1,1)},
                            {'25': Rational(1,1)},
                            {'36': Rational(1,1)},
                            {'41': Rational(1,1)},
                            {'42': Rational(1,1), '43': Rational(1,1)},
                            {'45': Rational(1,1), '54': Rational(1,1)},
                            {'46': Rational(1,1), '64': Rational(1,1)},
                            {'51': Rational(1,1), '53': Rational(1,1)},
                            {'52': Rational(1,1)},
                            {'56': Rational(1,1), '65': Rational(1,1)},
                            {'61': Rational(1,1), '62': Rational(1,1)},
                            {'63': Rational(1,1)}
                        ],
                        'dim': 15,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 5
                    }
                ],
                'dim': 36,
                'id': 'photoelastic',
                'kind': 'polar',
                'multiplicities': {'A1': 3, 'A2': 1, 'E': 4, 'T1': 3, 'T2': 5},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'1111': Rational(1,1), '2222': Rational(1,1), '3333': Rational(1,1)},
                            {
                                '1122': Rational(1,1),
                                '1133': Rational(1,1),
                                '2112': Rational(1,1),
                                '2233': Rational(1,1),
                                '3113': Rational(1,1),
                                '3223': Rational(1,1)
                            }
                        ],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A1',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '1122': Rational(1,1),
                                '1133': Rational(-1,1),
                                '2112': Rational(-1,1),
                                '2233': Rational(1,1),
                                '3113': Rational(1,1),
                                '3223': Rational(-1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A2',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {'1111': Rational(1,1), '3333': Rational(-1,1)},
                            {'1122': Rational(1,1), '3113': Rational(-1,1)},
                            {'1133': Rational(1,1), '3223': Rational(-1,1)},
                            {'2112': Rational(1,1), '3223': Rational(-1,1)},
                            {'2222': Rational(1,1), '3333': Rational(-1,1)},
                            {'2233': Rational(1,1), '3113': Rational(-1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'E',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'1112': Rational(1,1), '2122': Rational(-1,1)},
                            {'1113': Rational(1,1), '3133': Rational(-1,1)},
                            {'1222': Rational(1,1), '2111': Rational(-1,1)},
                            {'1223': Rational(1,1), '3122': Rational(-1,1)},
                            {'1233': Rational(1,1), '2133': Rational(-1,1)},
                            {'1333': Rational(1,1), '3111': Rational(-1,1)},
                            {'2113': Rational(1,1), '3112': Rational(-1,1)},
                            {'2223': Rational(1,1), '3233': Rational(-1,1)},
                            {'2333': Rational(1,1), '3222': Rational(-1,1)}
                        ],
                        'dim': 9,
                        'field': 'Q',
                        'irrep': 'T1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'1112': Rational(1,1), '2122': Rational(1,1)},
                            {'1113': Rational(1,1), '3133': Rational(1,1)},
                            {'1123': Rational(1,1)},
                            {'1222': Rational(1,1), '2111': Rational(1,1)},
                            {'1223': Rational(1,1), '3122': Rational(1,1)},
                            {'1233': Rational(1,1), '2133': Rational(1,1)},
                            {'1333': Rational(1,1), '3111': Rational(1,1)},
                            {'2113': Rational(1,1), '3112': Rational(1,1)},
                            {'2123': Rational(1,1)},
                            {'2223': Rational(1,1), '3233': Rational(1,1)},
                            {'2333': Rational(1,1), '3222': Rational(1,1)},
                            {'3123': Rational(1,1)}
                        ],
                        'dim': 12,
                        'field': 'Q',
                        'irrep': 'T2',
                        'multiplicity': 4
                    }
                ],
                'dim': 30,
                'id': 'third-harmonic',
                'kind': 'polar',
                'multiplicities': {'A1': 2, 'A2': 1, 'E': 3, 'T1': 3, 'T2': 4},
                'rank': 4
            },
            {
                'dim': 81,
                'id': 'general-4',
                'kind': 'polar',
                'multiplicities': {'A1': 4, 'A2': 3, 'E': 7, 'T1': 10, 'T2': 10},
                'rank': 4
            }
        ]
    },
    'character_table': {
        'class_count': 5,
        'classes': [
            {
                'ambivalent': True,
                'angle': [0, 1],
                'axis_order_n': 1,
                'axis_type': 'identity',
                'centralizer_order': 24,
                'det': 1,
                'display': 'E',
                'element_order': 1,
                'id': 'E',
                'inverse_class': 'E',
                'label': 'E',
                'pole': {'kind': 'none'},
                'power_map': 'E',
                'power_maps': {'2': 'E', '3': 'E'},
                'size': 1
            },
            {
                'ambivalent': True,
                'angle': [1, 3],
                'axis_order_n': 3,
                'axis_type': 'rotation-axis',
                'centralizer_order': 3,
                'det': 1,
                'display': '8C_{3}',
                'element_order': 3,
                'id': 'C3',
                'inverse_class': 'C3',
                'label': '8C_3',
                'pole': {'cartesian': [Rational(1,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C3',
                'power_maps': {'2': 'C3', '3': 'E'},
                'size': 8
            },
            {
                'ambivalent': True,
                'angle': [1, 2],
                'axis_order_n': 2,
                'axis_type': 'rotation-axis',
                'centralizer_order': 8,
                'det': 1,
                'display': '3C_{2}',
                'element_order': 2,
                'id': 'C2',
                'inverse_class': 'C2',
                'label': '3C_2',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                'power_map': 'E',
                'power_maps': {'2': 'E', '3': 'C2'},
                'size': 3
            },
            {
                'ambivalent': True,
                'angle': [1, 4],
                'axis_order_n': 4,
                'axis_type': 'rotation-axis',
                'centralizer_order': 4,
                'det': -1,
                'display': '6S_{4}',
                'element_order': 4,
                'id': 'S4',
                'inverse_class': 'S4',
                'label': '6S_4',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                'power_map': 'C2',
                'power_maps': {'2': 'C2', '3': 'S4'},
                'size': 6
            },
            {
                'ambivalent': True,
                'angle': [0, 1],
                'axis_order_n': 2,
                'axis_type': 'diagonal-mirror',
                'centralizer_order': 4,
                'det': -1,
                'display': '6\\sigma_{d}',
                'element_order': 2,
                'id': 'sd',
                'inverse_class': 'sd',
                'label': '6sigma_d',
                'pole': {
                    'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)],
                    'kind': 'plane_normal'
                },
                'power_map': 'E',
                'power_maps': {'2': 'E', '3': 'sd'},
                'size': 6
            }
        ],
        'irreps': [
            {
                'bethe': 'Gamma_1',
                'bilbao': 'Gamma_1',
                'chi': [Rational(1,1), Rational(1,1), Rational(1,1), Rational(1,1), Rational(1,1)],
                'conjugate_of': None,
                'dim': 1,
                'display': 'A_{1}',
                'frobenius_schur': 1,
                'id': 'A1',
                'image': 'C_1',
                'kernel': 'n10',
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
                'bethe': 'Gamma_2',
                'bilbao': 'Gamma_2',
                'chi': [Rational(1,1), Rational(1,1), Rational(1,1), Rational(-1,1), Rational(-1,1)],
                'conjugate_of': None,
                'dim': 1,
                'display': 'A_{2}',
                'frobenius_schur': 1,
                'id': 'A2',
                'image': 'C_2',
                'kernel': 'n09',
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
                'bethe': 'Gamma_3',
                'bilbao': 'Gamma_3',
                'chi': [Rational(2,1), Rational(-1,1), Rational(2,1), Rational(0,1), Rational(0,1)],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E',
                'frobenius_schur': 1,
                'id': 'E',
                'image': 'C_3v',
                'kernel': 'n04',
                'label': 'E',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [
                            [(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]
                        ],
                        [
                            [(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]
                        ],
                        [
                            [(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]
                        ],
                        [
                            [(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))]
                        ],
                        [
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)],
                            [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))]
                        ],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(1,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]],
                        [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))],
                            [(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))],
                            [(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))],
                            [(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))],
                            [(Rational(1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)]
                        ],
                        [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]],
                        [
                            [Rational(0,1), (Rational(1,1)*exp(2*pi*I*Rational(1,3)))],
                            [(Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), Rational(0,1)]
                        ],
                        [[Rational(0,1), Rational(1,1)], [Rational(1,1), Rational(0,1)]]
                    ],
                    'construction': {
                        'basis': "f_k = sum_j zeta_3^{-jk} e_j,  k = 1..2, on the sum-zero subspace of the coset permutation module, where g e_j' = e_j, j' the coset that contains xi_j g",
                        'cosets': [0, 1, 2],
                        'degree': 3,
                        'method': 'perm-dft',
                        'note': 'D_kl(g) = (1/n) sum_i zeta_n^{i k - sigma_g(i) l}',
                        'subgroup_elements': [0, 9, 10, 11, 12, 13, 21, 23],
                        'subgroup_order': 8
                    },
                    'dim': 2,
                    'unitary': True
                },
                'mulliken': 'E',
                'pair_label': None
            },
            {
                'bethe': 'Gamma_4',
                'bilbao': 'Gamma_5',
                'chi': [Rational(3,1), Rational(0,1), Rational(-1,1), Rational(1,1), Rational(-1,1)],
                'conjugate_of': None,
                'dim': 3,
                'display': 'T_{1}',
                'frobenius_schur': 1,
                'id': 'T1',
                'image': 'O',
                'kernel': 'n00',
                'label': 'T_1',
                'matrices': {
                    'by_element': [
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ],
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ]
                    ],
                    'construction': {
                        'by': 'A2',
                        'from': 'T2',
                        'method': 'twist',
                        'note': 'D = D^from (x) lambda, lambda 1-dimensional'
                    },
                    'dim': 3,
                    'unitary': True
                },
                'mulliken': 'T_1',
                'pair_label': None
            },
            {
                'bethe': 'Gamma_5',
                'bilbao': 'Gamma_4',
                'chi': [Rational(3,1), Rational(0,1), Rational(-1,1), Rational(-1,1), Rational(1,1)],
                'conjugate_of': None,
                'dim': 3,
                'display': 'T_{2}',
                'frobenius_schur': 1,
                'id': 'T2',
                'image': 'T_d',
                'kernel': 'n00',
                'label': 'T_2',
                'matrices': {
                    'by_element': [
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ],
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ]
                    ],
                    'construction': {
                        'basis': 'the Cartesian frame of CONVENTIONS.md section 3',
                        'method': 'defining',
                        'note': 'D(g) = P(g) = elements.items[g].matrix, in the row-vector convention of CONVENTIONS.md section 4'
                    },
                    'dim': 3,
                    'unitary': True
                },
                'mulliken': 'T_2',
                'pair_label': None
            }
        ]
    },
    'clebsch_gordan': {
        'irreps': ['A1', 'A2', 'E', 'T1', 'T2'],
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
                'b': 'E',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E',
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
                'b': 'T1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'T1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 3}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A1',
                'b': 'T2',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'T2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 3}]}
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
                'b': 'E',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'E',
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
                'b': 'T1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'T2',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 3}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A2',
                'b': 'T2',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'T1',
                        'kappa': 1,
                        'partners': [
                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]},
                            {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}]},
                            {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 3}]}
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E',
                'b': 'E',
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
                        'c': 'E',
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
                'a': 'E',
                'b': 'T1',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'T1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': Rational(1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'E',
                'b': 'T2',
                'couplings': [
                    {
                        'N': Rational(2,1),
                        'c': 'T1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 1}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 2},
                                    {'e': Rational(1,1), 'i': 2, 'k': 2}
                                ]
                            },
                            {
                                'mu': 3,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 3},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1',
                'b': 'T1',
                'couplings': [
                    {
                        'N': Rational(3,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 2, 'k': 2},
                                    {'e': Rational(1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'E',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 2, 'k': 3}, {'e': Rational(-1,1), 'i': 3, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(1,1), 'i': 3, 'k': 1}]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 2, 'k': 3}, {'e': Rational(1,1), 'i': 3, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 3}, {'e': Rational(1,1), 'i': 3, 'k': 1}]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T1',
                'b': 'T2',
                'couplings': [
                    {
                        'N': Rational(3,1),
                        'c': 'A2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 2, 'k': 2},
                                    {'e': Rational(1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'E',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': Rational(-1,1), 'i': 2, 'k': 2},
                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 2, 'k': 3}, {'e': Rational(1,1), 'i': 3, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 3}, {'e': Rational(1,1), 'i': 3, 'k': 1}]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 2, 'k': 3}, {'e': Rational(-1,1), 'i': 3, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(1,1), 'i': 3, 'k': 1}]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'T2',
                'b': 'T2',
                'couplings': [
                    {
                        'N': Rational(3,1),
                        'c': 'A1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 2, 'k': 2},
                                    {'e': Rational(1,1), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(3,1),
                        'c': 'E',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [
                                    {'e': Rational(1,1), 'i': 1, 'k': 1},
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            },
                            {
                                'mu': 2,
                                'terms': [
                                    {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 1, 'k': 1},
                                    {'e': Rational(1,1), 'i': 2, 'k': 2},
                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3, 'k': 3}
                                ]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T1',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 2, 'k': 3}, {'e': Rational(-1,1), 'i': 3, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': Rational(-1,1), 'i': 1, 'k': 3}, {'e': Rational(1,1), 'i': 3, 'k': 1}]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(-1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    },
                    {
                        'N': Rational(2,1),
                        'c': 'T2',
                        'kappa': 1,
                        'partners': [
                            {
                                'mu': 1,
                                'terms': [{'e': Rational(1,1), 'i': 2, 'k': 3}, {'e': Rational(1,1), 'i': 3, 'k': 2}]
                            },
                            {
                                'mu': 2,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 3}, {'e': Rational(1,1), 'i': 3, 'k': 1}]
                            },
                            {
                                'mu': 3,
                                'terms': [{'e': Rational(1,1), 'i': 1, 'k': 2}, {'e': Rational(1,1), 'i': 2, 'k': 1}]
                            }
                        ],
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'elements': {
        'count': 24,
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
                'angle': [1, 3],
                'class_id': 'C3',
                'class_label': '8C_3',
                'det': 1,
                'euler': {'alpha': {'turn': [-1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 2]}},
                'index': 1,
                'inverse': 2,
                'matrix': [
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 4, 'axis_index': 1, 'name': 'C_3(1)^+', 'root': 'C_3', 'sense': '+'},
                'order': 3,
                'pole': {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_3'
            },
            {
                'angle': [2, 3],
                'class_id': 'C3',
                'class_label': '8C_3',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [-1, 4]}},
                'index': 2,
                'inverse': 1,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 4, 'axis_index': 1, 'name': 'C_3(1)^-', 'root': 'C_3', 'sense': '-'},
                'order': 3,
                'pole': {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_3^2'
            },
            {
                'angle': [1, 3],
                'class_id': 'C3',
                'class_label': '8C_3',
                'det': 1,
                'euler': {'alpha': {'turn': [-1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [0, 1]}},
                'index': 3,
                'inverse': 4,
                'matrix': [
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 4, 'axis_index': 2, 'name': 'C_3(2)^+', 'root': 'C_3', 'sense': '+'},
                'order': 3,
                'pole': {'cartesian': [Rational(-1,1), Rational(1,1), Rational(-1,1)], 'kind': 'axis'},
                'symbol': 'C_3'
            },
            {
                'angle': [2, 3],
                'class_id': 'C3',
                'class_label': '8C_3',
                'det': 1,
                'euler': {'alpha': {'turn': [1, 2]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [-1, 4]}},
                'index': 4,
                'inverse': 3,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 4, 'axis_index': 2, 'name': 'C_3(2)^-', 'root': 'C_3', 'sense': '-'},
                'order': 3,
                'pole': {'cartesian': [Rational(-1,1), Rational(1,1), Rational(-1,1)], 'kind': 'axis'},
                'symbol': 'C_3^2'
            },
            {
                'angle': [1, 3],
                'class_id': 'C3',
                'class_label': '8C_3',
                'det': 1,
                'euler': {'alpha': {'turn': [1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 2]}},
                'index': 5,
                'inverse': 6,
                'matrix': [
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 4, 'axis_index': 3, 'name': 'C_3(3)^+', 'root': 'C_3', 'sense': '+'},
                'order': 3,
                'pole': {'cartesian': [Rational(1,1), Rational(-1,1), Rational(-1,1)], 'kind': 'axis'},
                'symbol': 'C_3'
            },
            {
                'angle': [2, 3],
                'class_id': 'C3',
                'class_label': '8C_3',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 4]}},
                'index': 6,
                'inverse': 5,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 4, 'axis_index': 3, 'name': 'C_3(3)^-', 'root': 'C_3', 'sense': '-'},
                'order': 3,
                'pole': {'cartesian': [Rational(1,1), Rational(-1,1), Rational(-1,1)], 'kind': 'axis'},
                'symbol': 'C_3^2'
            },
            {
                'angle': [1, 3],
                'class_id': 'C3',
                'class_label': '8C_3',
                'det': 1,
                'euler': {'alpha': {'turn': [1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [0, 1]}},
                'index': 7,
                'inverse': 8,
                'matrix': [
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 4, 'axis_index': 4, 'name': 'C_3(4)^+', 'root': 'C_3', 'sense': '+'},
                'order': 3,
                'pole': {'cartesian': [Rational(1,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_3'
            },
            {
                'angle': [2, 3],
                'class_id': 'C3',
                'class_label': '8C_3',
                'det': 1,
                'euler': {'alpha': {'turn': [1, 2]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 4]}},
                'index': 8,
                'inverse': 7,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 4, 'axis_index': 4, 'name': 'C_3(4)^-', 'root': 'C_3', 'sense': '-'},
                'order': 3,
                'pole': {'cartesian': [Rational(1,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_3^2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '3C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 2]}},
                'index': 9,
                'inverse': 9,
                'matrix': [
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 1, 'name': 'C_2(1)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '3C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [0, 1]}},
                'index': 10,
                'inverse': 10,
                'matrix': [
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 2, 'name': 'C_2(2)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': '3C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [1, 2]}},
                'index': 11,
                'inverse': 11,
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 3, 'name': 'C_2(3)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 4],
                'class_id': 'S4',
                'class_label': '6S_4',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-1, 4]}},
                'index': 12,
                'inverse': 13,
                'matrix': [
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 1, 'name': 'S_4(1)^+', 'root': 'S_4', 'sense': '+'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                'symbol': 'S_4'
            },
            {
                'angle': [3, 4],
                'class_id': 'S4',
                'class_label': '6S_4',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 4]}},
                'index': 13,
                'inverse': 12,
                'matrix': [
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 1, 'name': 'S_4(1)^-', 'root': 'S_4', 'sense': '-'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                'symbol': 'S_4^3'
            },
            {
                'angle': [1, 4],
                'class_id': 'S4',
                'class_label': '6S_4',
                'det': -1,
                'euler': {'alpha': {'turn': [1, 2]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 2]}},
                'index': 14,
                'inverse': 15,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 2, 'name': 'S_4(2)^+', 'root': 'S_4', 'sense': '+'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'S_4'
            },
            {
                'angle': [3, 4],
                'class_id': 'S4',
                'class_label': '6S_4',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [0, 1]}},
                'index': 15,
                'inverse': 14,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 2, 'name': 'S_4(2)^-', 'root': 'S_4', 'sense': '-'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'S_4^3'
            },
            {
                'angle': [1, 4],
                'class_id': 'S4',
                'class_label': '6S_4',
                'det': -1,
                'euler': {'alpha': {'turn': [-1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 4]}},
                'index': 16,
                'inverse': 17,
                'matrix': [
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 3, 'name': 'S_4(3)^+', 'root': 'S_4', 'sense': '+'},
                'order': 4,
                'pole': {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'S_4'
            },
            {
                'angle': [3, 4],
                'class_id': 'S4',
                'class_label': '6S_4',
                'det': -1,
                'euler': {'alpha': {'turn': [1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [-1, 4]}},
                'index': 17,
                'inverse': 16,
                'matrix': [
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 3, 'name': 'S_4(3)^-', 'root': 'S_4', 'sense': '-'},
                'order': 4,
                'pole': {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'S_4^3'
            },
            {
                'angle': [0, 1],
                'class_id': 'sd',
                'class_label': '6sigma_d',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 2]}},
                'index': 18,
                'inverse': 18,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {
                    'axis_count': 6,
                    'axis_index': 1,
                    'name': 'sigma_d(1)',
                    'root': 'sigma_d',
                    'sense': None
                },
                'order': 2,
                'pole': {
                    'cartesian': [Rational(-1,1), Rational(0,1), Rational(1,1)],
                    'kind': 'plane_normal'
                },
                'symbol': 'sigma_d'
            },
            {
                'angle': [0, 1],
                'class_id': 'sd',
                'class_label': '6sigma_d',
                'det': -1,
                'euler': {'alpha': {'turn': [-1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [-1, 4]}},
                'index': 19,
                'inverse': 19,
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)]
                ],
                'operation': {
                    'axis_count': 6,
                    'axis_index': 2,
                    'name': 'sigma_d(2)',
                    'root': 'sigma_d',
                    'sense': None
                },
                'order': 2,
                'pole': {
                    'cartesian': [Rational(0,1), Rational(-1,1), Rational(1,1)],
                    'kind': 'plane_normal'
                },
                'symbol': 'sigma_d'
            },
            {
                'angle': [0, 1],
                'class_id': 'sd',
                'class_label': '6sigma_d',
                'det': -1,
                'euler': {'alpha': {'turn': [1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 4]}},
                'index': 20,
                'inverse': 20,
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)]
                ],
                'operation': {
                    'axis_count': 6,
                    'axis_index': 3,
                    'name': 'sigma_d(3)',
                    'root': 'sigma_d',
                    'sense': None
                },
                'order': 2,
                'pole': {
                    'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)],
                    'kind': 'plane_normal'
                },
                'symbol': 'sigma_d'
            },
            {
                'angle': [0, 1],
                'class_id': 'sd',
                'class_label': '6sigma_d',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [1, 4]}},
                'index': 21,
                'inverse': 21,
                'matrix': [
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {
                    'axis_count': 6,
                    'axis_index': 4,
                    'name': 'sigma_d(4)',
                    'root': 'sigma_d',
                    'sense': None
                },
                'order': 2,
                'pole': {
                    'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)],
                    'kind': 'plane_normal'
                },
                'symbol': 'sigma_d'
            },
            {
                'angle': [0, 1],
                'class_id': 'sd',
                'class_label': '6sigma_d',
                'det': -1,
                'euler': {'alpha': {'turn': [1, 2]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [0, 1]}},
                'index': 22,
                'inverse': 22,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {
                    'axis_count': 6,
                    'axis_index': 5,
                    'name': 'sigma_d(5)',
                    'root': 'sigma_d',
                    'sense': None
                },
                'order': 2,
                'pole': {
                    'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)],
                    'kind': 'plane_normal'
                },
                'symbol': 'sigma_d'
            },
            {
                'angle': [0, 1],
                'class_id': 'sd',
                'class_label': '6sigma_d',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [-1, 4]}},
                'index': 23,
                'inverse': 23,
                'matrix': [
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {
                    'axis_count': 6,
                    'axis_index': 6,
                    'name': 'sigma_d(6)',
                    'root': 'sigma_d',
                    'sense': None
                },
                'order': 2,
                'pole': {
                    'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)],
                    'kind': 'plane_normal'
                },
                'symbol': 'sigma_d'
            }
        ],
        'multiplication_table': [
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
            [1, 2, 0, 6, 10, 8, 9, 4, 11, 3, 7, 5, 16, 19, 23, 13, 18, 14, 12, 15, 22, 20, 21, 17],
            [2, 0, 1, 9, 7, 11, 3, 10, 5, 6, 4, 8, 18, 15, 17, 19, 12, 23, 16, 13, 21, 22, 20, 14],
            [3, 8, 10, 4, 0, 2, 11, 6, 9, 1, 5, 7, 19, 16, 12, 21, 22, 15, 23, 14, 18, 17, 13, 20],
            [4, 9, 5, 0, 3, 10, 7, 11, 1, 8, 2, 6, 14, 22, 19, 17, 13, 21, 20, 12, 23, 15, 16, 18],
            [5, 4, 9, 8, 11, 6, 0, 2, 10, 7, 3, 1, 20, 17, 21, 12, 14, 18, 13, 22, 15, 16, 23, 19],
            [6, 11, 7, 10, 1, 0, 5, 9, 3, 2, 8, 4, 15, 18, 16, 20, 21, 13, 17, 23, 12, 14, 19, 22],
            [7, 6, 11, 2, 9, 4, 10, 8, 0, 5, 1, 3, 17, 20, 13, 23, 15, 22, 21, 18, 14, 19, 12, 16],
            [8, 10, 3, 11, 5, 9, 1, 0, 7, 4, 6, 2, 22, 14, 20, 16, 23, 12, 19, 21, 13, 18, 17, 15],
            [9, 5, 4, 7, 2, 1, 8, 3, 6, 0, 11, 10, 13, 12, 18, 22, 20, 19, 14, 17, 16, 23, 15, 21],
            [10, 3, 8, 1, 6, 7, 4, 5, 2, 11, 0, 9, 23, 21, 15, 14, 19, 20, 22, 16, 17, 13, 18, 12],
            [11, 7, 6, 5, 8, 3, 2, 1, 4, 10, 9, 0, 21, 23, 22, 18, 17, 16, 15, 20, 19, 12, 14, 13],
            [12, 14, 19, 22, 17, 18, 16, 15, 20, 13, 21, 23, 9, 0, 5, 3, 8, 2, 1, 4, 6, 11, 7, 10],
            [13, 18, 17, 15, 19, 14, 20, 22, 16, 12, 23, 21, 0, 9, 1, 7, 6, 4, 5, 2, 8, 10, 3, 11],
            [14, 19, 12, 16, 21, 20, 13, 17, 23, 22, 15, 18, 8, 4, 10, 0, 1, 5, 9, 3, 7, 6, 11, 2],
            [15, 16, 23, 19, 13, 17, 21, 20, 12, 18, 14, 22, 2, 6, 0, 10, 3, 7, 11, 1, 5, 4, 9, 8],
            [16, 23, 15, 21, 14, 12, 18, 13, 22, 19, 20, 17, 3, 1, 8, 6, 11, 0, 2, 10, 9, 5, 4, 7],
            [17, 13, 18, 12, 22, 21, 15, 23, 14, 20, 19, 16, 5, 7, 4, 2, 0, 11, 6, 9, 10, 3, 8, 1],
            [18, 17, 13, 20, 23, 16, 12, 19, 21, 15, 22, 14, 6, 2, 11, 9, 5, 1, 0, 7, 3, 8, 10, 4],
            [19, 12, 14, 13, 15, 23, 22, 21, 18, 16, 17, 20, 1, 3, 2, 4, 9, 10, 8, 0, 11, 7, 6, 5],
            [20, 21, 22, 23, 18, 13, 14, 12, 15, 17, 16, 19, 7, 5, 6, 8, 10, 9, 4, 11, 0, 1, 2, 3],
            [21, 22, 20, 14, 16, 15, 17, 18, 19, 23, 12, 13, 10, 11, 3, 5, 4, 6, 7, 8, 2, 0, 1, 9],
            [22, 20, 21, 17, 12, 19, 23, 16, 13, 14, 18, 15, 4, 8, 9, 11, 7, 3, 10, 5, 1, 2, 0, 6],
            [23, 15, 16, 18, 20, 22, 19, 14, 17, 21, 13, 12, 11, 10, 7, 1, 2, 8, 3, 6, 4, 9, 5, 0]
        ]
    },
    'fundamental_domain': {
        'cell': {
            'facets': [
                {
                    'angle': [1, 3],
                    'distance': (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                    'element': 1,
                    'inverse': 2,
                    'unit_axis': [
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12)))
                    ]
                },
                {
                    'angle': [1, 3],
                    'distance': (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                    'element': 3,
                    'inverse': 4,
                    'unit_axis': [
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12)))
                    ]
                },
                {
                    'angle': [1, 3],
                    'distance': (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                    'element': 5,
                    'inverse': 6,
                    'unit_axis': [
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12)))
                    ]
                },
                {
                    'angle': [1, 3],
                    'distance': (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                    'element': 7,
                    'inverse': 8,
                    'unit_axis': [
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12)))
                    ]
                }
            ],
            'shape': 'octahedron',
            'vertices': [
                [Rational(0,1), Rational(0,1), Rational(1,1)],
                [Rational(0,1), Rational(1,1), Rational(0,1)],
                [Rational(1,1), Rational(0,1), Rational(0,1)],
                [Rational(-1,1), Rational(0,1), Rational(0,1)],
                [Rational(0,1), Rational(-1,1), Rational(0,1)],
                [Rational(0,1), Rational(0,1), Rational(-1,1)]
            ]
        },
        'components': ['proper'],
        'harmonics': {
            'blocks': 'rotation/Td#/subduction_basis',
            'count': [
                {'J': 0, 'harmonics': 1, 'invariants': 1, 'p': 1},
                {'J': 0, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 1, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 1, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 2, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 2, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 3, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 3, 'harmonics': 7, 'invariants': 1, 'p': -1},
                {'J': 4, 'harmonics': 9, 'invariants': 1, 'p': 1},
                {'J': 4, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 5, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 5, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 6, 'harmonics': 13, 'invariants': 1, 'p': 1},
                {'J': 6, 'harmonics': 13, 'invariants': 1, 'p': -1},
                {'J': 7, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 7, 'harmonics': 15, 'invariants': 1, 'p': -1},
                {'J': 8, 'harmonics': 17, 'invariants': 1, 'p': 1},
                {'J': 8, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 9, 'harmonics': 19, 'invariants': 1, 'p': 1},
                {'J': 9, 'harmonics': 19, 'invariants': 1, 'p': -1},
                {'J': 10, 'harmonics': 21, 'invariants': 1, 'p': 1},
                {'J': 10, 'harmonics': 21, 'invariants': 1, 'p': -1}
            ],
            'determinant': 'A2',
            'euler': 'rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler',
            'generating_function': {
                'denominator': [3, 3, 4, 4],
                'numerators': [
                    {'coefficients': [1, 0, 0, 5, 7, 0, 0, -13], 'irrep_id': 'A1', 'parity': '(-1)^J'},
                    {
                        'coefficients': [0, 0, 0, 0, 0, 0, 13, 0, 0, -7, -5, 0, 0, -1],
                        'irrep_id': 'A2',
                        'parity': '-(-1)^J'
                    }
                ]
            },
            'norm': {
                'divisor': {'coefficient': 2, 'constant': 1, 'index_symbol': 'J'},
                'rule': 'the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)',
                'volume': 'rotation/Td#/fundamental_domain/volumes/domain'
            },
            'rule': "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
            'trivial': 'A1'
        },
        'space': {
            'lens': {'reason': 'not-defined-for-family', 'value': None},
            'name': 'octahedral space'
        },
        'volumes': {
            'cell': {'coefficient': [2, 3], 'dimension': 3, 'pi_power': 2},
            'domain': {'coefficient': [2, 3], 'dimension': 3, 'pi_power': 2},
            'group': {'coefficient': [24, 1], 'dimension': 0, 'pi_power': 0},
            'o3': {'coefficient': [16, 1], 'dimension': 3, 'pi_power': 2}
        }
    },
    'fusion': {
        'identity': 'A1',
        'irreps': ['A1', 'A2', 'E', 'T1', 'T2'],
        'kind': 'table',
        'n_irreps': 5,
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
                'b': 'E',
                'diagonal': False,
                'display': 'E',
                'terms': [{'irrep': 'E', 'mult': 1}]
            },
            {
                'a': 'A1',
                'b': 'T1',
                'diagonal': False,
                'display': 'T_1',
                'terms': [{'irrep': 'T1', 'mult': 1}]
            },
            {
                'a': 'A1',
                'b': 'T2',
                'diagonal': False,
                'display': 'T_2',
                'terms': [{'irrep': 'T2', 'mult': 1}]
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
                'b': 'E',
                'diagonal': False,
                'display': 'E',
                'terms': [{'irrep': 'E', 'mult': 1}]
            },
            {
                'a': 'A2',
                'b': 'T1',
                'diagonal': False,
                'display': 'T_2',
                'terms': [{'irrep': 'T2', 'mult': 1}]
            },
            {
                'a': 'A2',
                'b': 'T2',
                'diagonal': False,
                'display': 'T_1',
                'terms': [{'irrep': 'T1', 'mult': 1}]
            },
            {
                'a': 'E',
                'antisymmetric': [{'irrep': 'A2', 'mult': 1}],
                'b': 'E',
                'diagonal': True,
                'display': 'A_1 + {A_2} + E',
                'symmetric': [{'irrep': 'A1', 'mult': 1}, {'irrep': 'E', 'mult': 1}],
                'terms': [{'irrep': 'A1', 'mult': 1}, {'irrep': 'A2', 'mult': 1}, {'irrep': 'E', 'mult': 1}]
            },
            {
                'a': 'E',
                'b': 'T1',
                'diagonal': False,
                'display': 'T_1 + T_2',
                'terms': [{'irrep': 'T1', 'mult': 1}, {'irrep': 'T2', 'mult': 1}]
            },
            {
                'a': 'E',
                'b': 'T2',
                'diagonal': False,
                'display': 'T_1 + T_2',
                'terms': [{'irrep': 'T1', 'mult': 1}, {'irrep': 'T2', 'mult': 1}]
            },
            {
                'a': 'T1',
                'antisymmetric': [{'irrep': 'T1', 'mult': 1}],
                'b': 'T1',
                'diagonal': True,
                'display': 'A_1 + E + {T_1} + T_2',
                'symmetric': [{'irrep': 'A1', 'mult': 1}, {'irrep': 'E', 'mult': 1}, {'irrep': 'T2', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1', 'mult': 1},
                    {'irrep': 'E', 'mult': 1},
                    {'irrep': 'T1', 'mult': 1},
                    {'irrep': 'T2', 'mult': 1}
                ]
            },
            {
                'a': 'T1',
                'b': 'T2',
                'diagonal': False,
                'display': 'A_2 + E + T_1 + T_2',
                'terms': [
                    {'irrep': 'A2', 'mult': 1},
                    {'irrep': 'E', 'mult': 1},
                    {'irrep': 'T1', 'mult': 1},
                    {'irrep': 'T2', 'mult': 1}
                ]
            },
            {
                'a': 'T2',
                'antisymmetric': [{'irrep': 'T1', 'mult': 1}],
                'b': 'T2',
                'diagonal': True,
                'display': 'A_1 + E + {T_1} + T_2',
                'symmetric': [{'irrep': 'A1', 'mult': 1}, {'irrep': 'E', 'mult': 1}, {'irrep': 'T2', 'mult': 1}],
                'terms': [
                    {'irrep': 'A1', 'mult': 1},
                    {'irrep': 'E', 'mult': 1},
                    {'irrep': 'T1', 'mult': 1},
                    {'irrep': 'T2', 'mult': 1}
                ]
            }
        ]
    },
    'group': {
        'abstract_type': 'S_4',
        'allowed_properties': [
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
                'jahn': '[V3]',
                'properties': ['the real part of the second-order susceptibility without dispersion'],
                'spaces': ['polar-3']
            },
            {
                'jahn': 'V3',
                'properties': ['the real part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            }
        ],
        'alternative_names': [],
        'altmann_T': 73,
        'automorphisms': {
            'class_orbits': [['E'], ['C3'], ['C2'], ['S4'], ['sd']],
            'induced_class_orbits': [['E'], ['C3'], ['C2'], ['S4'], ['sd']],
            'induced_irrep_orbits': [['A1'], ['A2'], ['E'], ['T1'], ['T2']],
            'induced_order': 24,
            'inner_order': 24,
            'irrep_orbits': [['A1'], ['A2'], ['E'], ['T1'], ['T2']],
            'order': 24,
            'outer_order': 1
        },
        'center': {'index': 24, 'node': 'n00', 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'},
        'centralizer': {'normalizer_index': 24, 'schoenflies': 'C_i'},
        'commutator_subgroup': {'index': 2, 'node': 'n09', 'o3_class': 'T', 'order': 12, 'schoenflies': 'T'},
        'contains_inversion': False,
        'contains_sigma_h': False,
        'conway_smith': 'TO',
        'crystal_family': 'cubic',
        'crystal_system': 'cubic',
        'crystallographic': True,
        'determinant_character': 'A2',
        'family': {'reason': 'not-defined-for-family', 'value': None},
        'gap_smallgroup_id': [24, 12],
        'hermann_mauguin': '-43m',
        'hk': {'H': 'O', 'K': 'T'},
        'ihrig_golubitsky': 'O^-',
        'lattices': [
            {'bravais': 'cP', 'holohedry': 'O_h'},
            {'bravais': 'cI', 'holohedry': 'O_h'},
            {'bravais': 'cF', 'holohedry': 'O_h'}
        ],
        'laue_class': {'index': 2, 'schoenflies': 'O_h'},
        'normalizer': {'index': 2, 'schoenflies': 'O_h'},
        'o3_conjugates': [],
        'olive': 'O^-',
        'orbifold': '*332',
        'order': 24,
        'polar': False,
        'principal_axis': {'reason': 'not-defined-for-family', 'value': None},
        'product_form': {
            'count': {'direct': 0, 'semidirect': 2},
            'decomposable': True,
            'direct': [],
            'rotation_subgroup': {
                'improper_complements': [
                    {'kind': 'semidirect', 'node': 'n02', 'o3_class': 'C1v', 'schoenflies': 'C_s'}
                ],
                'index': 2,
                'node': 'n09',
                'o3_class': 'T',
                'schoenflies': 'T'
            },
            'semidirect': [
                {
                    'H': {
                        'class_ids': ['C2', 'C3', 'E'],
                        'class_size': 1,
                        'node': 'n09',
                        'o3_class': 'T',
                        'order': 12,
                        'schoenflies': 'T'
                    },
                    'K': {
                        'class_ids': ['E', 'sd'],
                        'class_size': 6,
                        'node': 'n02',
                        'o3_class': 'C1v',
                        'order': 2,
                        'schoenflies': 'C_s'
                    },
                    'symbol': 'T : C_s'
                },
                {
                    'H': {
                        'class_ids': ['C2', 'E'],
                        'class_size': 1,
                        'node': 'n04',
                        'o3_class': 'D2',
                        'order': 4,
                        'schoenflies': 'D_2'
                    },
                    'K': {
                        'class_ids': ['C3', 'E', 'sd'],
                        'class_size': 4,
                        'node': 'n07',
                        'o3_class': 'C3v',
                        'order': 6,
                        'schoenflies': 'C_3v'
                    },
                    'symbol': 'D_2 : C_3v'
                }
            ]
        },
        'rotation_subgroup': 'T',
        'schoenflies': 'T_d',
        'schur_multiplier': {'invariants': [2], 'order': 2, 'other_classes': 0, 'spinor_class': 'nontrivial'},
        'symmetry_number': 12,
        'type': 'III'
    },
    'invariants': {
        'hilbert_series': {'denominator': [2, 3, 4], 'numerator': [1]},
        'polynomial_ring': True,
        'polynomials': [
            {
                'degree': 2,
                'generator': True,
                'poly': {'0,0,2': Rational(1,1), '0,2,0': Rational(1,1), '2,0,0': Rational(1,1)},
                'primary': True
            },
            {'degree': 3, 'generator': True, 'poly': {'1,1,1': Rational(1,1)}, 'primary': True},
            {
                'degree': 4,
                'generator': True,
                'poly': {
                    '0,0,4': Rational(1,1),
                    '0,2,2': Rational(-3,1),
                    '0,4,0': Rational(1,1),
                    '2,0,2': Rational(-3,1),
                    '2,2,0': Rational(-3,1),
                    '4,0,0': Rational(1,1)
                },
                'primary': True
            }
        ],
        'vector_pairs': [
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 1},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 4},
                    {'a': 2, 'b': 1, 'count': 1},
                    {'a': 2, 'b': 2, 'count': 3},
                    {'a': 2, 'b': 3, 'count': 3},
                    {'a': 2, 'b': 4, 'count': 6},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 6},
                    {'a': 4, 'b': 1, 'count': 2},
                    {'a': 4, 'b': 2, 'count': 6},
                    {'a': 5, 'b': 1, 'count': 4}
                ],
                'kinds': ['polar', 'polar'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {
                                '0,0,1;0,0,1': Rational(1,1),
                                '0,1,0;0,1,0': Rational(1,1),
                                '1,0,0;1,0,0': Rational(1,1)
                            }
                        ]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {
                                '0,0,1;1,1,0': Rational(1,1),
                                '0,1,0;1,0,1': Rational(1,1),
                                '1,0,0;0,1,1': Rational(1,1)
                            }
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,0,1;0,0,3': Rational(1,1),
                                '0,1,0;0,3,0': Rational(1,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            },
                            {
                                '0,0,1;0,2,1': Rational(1,1),
                                '0,0,1;2,0,1': Rational(1,1),
                                '0,1,0;0,1,2': Rational(1,1),
                                '0,1,0;2,1,0': Rational(1,1),
                                '1,0,0;1,0,2': Rational(1,1),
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
                    {
                        'a': 2,
                        'b': 2,
                        'basis': [
                            {
                                '0,0,2;0,0,2': Rational(1,1),
                                '0,2,0;0,2,0': Rational(1,1),
                                '2,0,0;2,0,0': Rational(1,1)
                            },
                            {
                                '0,0,2;0,2,0': Rational(1,1),
                                '0,0,2;2,0,0': Rational(1,1),
                                '0,2,0;0,0,2': Rational(1,1),
                                '0,2,0;2,0,0': Rational(1,1),
                                '2,0,0;0,0,2': Rational(1,1),
                                '2,0,0;0,2,0': Rational(1,1)
                            },
                            {
                                '0,1,1;0,1,1': Rational(1,1),
                                '1,0,1;1,0,1': Rational(1,1),
                                '1,1,0;1,1,0': Rational(1,1)
                            }
                        ]
                    },
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,0,3;0,0,1': Rational(1,1),
                                '0,3,0;0,1,0': Rational(1,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {
                                '0,1,2;0,1,0': Rational(1,1),
                                '0,2,1;0,0,1': Rational(1,1),
                                '1,0,2;1,0,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(1,1),
                                '2,0,1;0,0,1': Rational(1,1),
                                '2,1,0;0,1,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 1},
                    {'a': 1, 'b': 3, 'count': 1},
                    {'a': 1, 'b': 4, 'count': 2},
                    {'a': 1, 'b': 5, 'count': 2},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 3},
                    {'a': 2, 'b': 3, 'count': 1},
                    {'a': 2, 'b': 4, 'count': 6},
                    {'a': 3, 'b': 1, 'count': 1},
                    {'a': 3, 'b': 2, 'count': 3},
                    {'a': 3, 'b': 3, 'count': 4},
                    {'a': 4, 'b': 1, 'count': 1},
                    {'a': 4, 'b': 2, 'count': 6},
                    {'a': 5, 'b': 1, 'count': 2}
                ],
                'kinds': ['polar', 'axial'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {
                                '0,0,1;1,1,0': Rational(1,1),
                                '0,1,0;1,0,1': Rational(1,1),
                                '1,0,0;0,1,1': Rational(1,1)
                            }
                        ]
                    },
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
                    {'a': 2, 'b': 1, 'basis': []},
                    {
                        'a': 2,
                        'b': 2,
                        'basis': [
                            {
                                '0,0,2;0,0,2': Rational(1,1),
                                '0,2,0;0,2,0': Rational(1,1),
                                '2,0,0;2,0,0': Rational(1,1)
                            },
                            {
                                '0,0,2;0,2,0': Rational(1,1),
                                '0,0,2;2,0,0': Rational(1,1),
                                '0,2,0;0,0,2': Rational(1,1),
                                '0,2,0;2,0,0': Rational(1,1),
                                '2,0,0;0,0,2': Rational(1,1),
                                '2,0,0;0,2,0': Rational(1,1)
                            },
                            {
                                '0,1,1;0,1,1': Rational(1,1),
                                '1,0,1;1,0,1': Rational(1,1),
                                '1,1,0;1,1,0': Rational(1,1)
                            }
                        ]
                    },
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
                'counts': [
                    {'a': 1, 'b': 1, 'count': 1},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 2},
                    {'a': 1, 'b': 4, 'count': 1},
                    {'a': 1, 'b': 5, 'count': 4},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 3},
                    {'a': 2, 'b': 3, 'count': 1},
                    {'a': 2, 'b': 4, 'count': 6},
                    {'a': 3, 'b': 1, 'count': 2},
                    {'a': 3, 'b': 2, 'count': 1},
                    {'a': 3, 'b': 3, 'count': 6},
                    {'a': 4, 'b': 1, 'count': 1},
                    {'a': 4, 'b': 2, 'count': 6},
                    {'a': 5, 'b': 1, 'count': 4}
                ],
                'kinds': ['axial', 'axial'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {
                                '0,0,1;0,0,1': Rational(1,1),
                                '0,1,0;0,1,0': Rational(1,1),
                                '1,0,0;1,0,0': Rational(1,1)
                            }
                        ]
                    },
                    {'a': 1, 'b': 2, 'basis': []},
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {
                                '0,0,1;0,0,3': Rational(1,1),
                                '0,1,0;0,3,0': Rational(1,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            },
                            {
                                '0,0,1;0,2,1': Rational(1,1),
                                '0,0,1;2,0,1': Rational(1,1),
                                '0,1,0;0,1,2': Rational(1,1),
                                '0,1,0;2,1,0': Rational(1,1),
                                '1,0,0;1,0,2': Rational(1,1),
                                '1,0,0;1,2,0': Rational(1,1)
                            }
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
                    {
                        'a': 2,
                        'b': 2,
                        'basis': [
                            {
                                '0,0,2;0,0,2': Rational(1,1),
                                '0,2,0;0,2,0': Rational(1,1),
                                '2,0,0;2,0,0': Rational(1,1)
                            },
                            {
                                '0,0,2;0,2,0': Rational(1,1),
                                '0,0,2;2,0,0': Rational(1,1),
                                '0,2,0;0,0,2': Rational(1,1),
                                '0,2,0;2,0,0': Rational(1,1),
                                '2,0,0;0,0,2': Rational(1,1),
                                '2,0,0;0,2,0': Rational(1,1)
                            },
                            {
                                '0,1,1;0,1,1': Rational(1,1),
                                '1,0,1;1,0,1': Rational(1,1),
                                '1,1,0;1,1,0': Rational(1,1)
                            }
                        ]
                    },
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {
                                '0,0,3;0,0,1': Rational(1,1),
                                '0,3,0;0,1,0': Rational(1,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {
                                '0,1,2;0,1,0': Rational(1,1),
                                '0,2,1;0,0,1': Rational(1,1),
                                '1,0,2;1,0,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(1,1),
                                '2,0,1;0,0,1': Rational(1,1),
                                '2,1,0;0,1,0': Rational(1,1)
                            }
                        ]
                    }
                ]
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/Td.json.gz',
        'levels': [
            {
                'dimension': 1,
                'level': 'A1',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 0, 0, 0, 0]}, 'polar': {'count': [1, 0, 0, 1, 1]}},
                'series': {
                    'axial': {'denominator': [3, 4], 'numerator': [0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [3, 4], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'level': 'A2',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 0, 0, 0, 0]}, 'polar': {'count': [1, 0, 0, 1, 1]}},
                'series': {
                    'axial': {'denominator': [3, 4], 'numerator': [0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [3, 4], 'numerator': [1]}
                }
            },
            {
                'dimension': 2,
                'level': 'E',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'irrep': 'E', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 0,
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 0,
                    'octupolar': 1,
                    'operator_span': 0,
                    'splits_first_order': {'axial': [0, 2], 'polar': [2]}
                },
                'rows': {'axial': {'count': [1, 0, 1, 1, 2]}, 'polar': {'count': [1, 0, 1, 1, 2]}},
                'series': {
                    'axial': {'denominator': [2, 3], 'numerator': [1, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 3], 'numerator': [1, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'level': 'T1',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'E', 'multiplicity': 1},
                        {'irrep': 'T1', 'multiplicity': 1},
                        {'irrep': 'T2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1, 2], 'polar': [1, 2]}
                },
                'rows': {'axial': {'count': [0, 1, 2, 2, 3]}, 'polar': {'count': [1, 1, 2, 3, 4]}},
                'series': {
                    'axial': {'denominator': [1, 4], 'numerator': [0, 1, 1, 0, 1]},
                    'polar': {'denominator': [1, 4], 'numerator': [1, 0, 1, 1]}
                }
            },
            {
                'dimension': 3,
                'level': 'T2',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'E', 'multiplicity': 1},
                        {'irrep': 'T1', 'multiplicity': 1},
                        {'irrep': 'T2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1, 2], 'polar': [1, 2]}
                },
                'rows': {'axial': {'count': [0, 1, 2, 2, 3]}, 'polar': {'count': [1, 1, 2, 3, 4]}},
                'series': {
                    'axial': {'denominator': [1, 4], 'numerator': [0, 1, 1, 0, 1]},
                    'polar': {'denominator': [1, 4], 'numerator': [1, 0, 1, 1]}
                }
            },
            {
                'dimension': 3,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 1},
                        {'irrep': 'E', 'multiplicity': 1},
                        {'irrep': 'T1', 'multiplicity': 1},
                        {'irrep': 'T2', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1, 2], 'polar': [1, 2]}
                },
                'rows': {'axial': {'count': [0, 1, 2, 2, 3]}, 'polar': {'count': [1, 1, 2, 3, 4]}},
                'series': {
                    'axial': {'denominator': [1, 4], 'numerator': [0, 1, 1, 0, 1]},
                    'polar': {'denominator': [1, 4], 'numerator': [1, 0, 1, 1]}
                }
            },
            {
                'dimension': 5,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A1', 'multiplicity': 2},
                        {'irrep': 'A2', 'multiplicity': 1},
                        {'irrep': 'E', 'multiplicity': 2},
                        {'irrep': 'T1', 'multiplicity': 3},
                        {'irrep': 'T2', 'multiplicity': 3}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 9,
                    'splits_first_order': {'axial': [0, 1, 2], 'polar': [0, 1, 2]}
                },
                'rows': {'axial': {'count': [1, 3, 5, 7, 9]}, 'polar': {'count': [2, 3, 5, 8, 10]}},
                'series': {
                    'axial': {'denominator': [1, 12], 'numerator': [1, 2, 2, 2, 2, 2, 3, 1, 2, 3, 2, 1, 2]},
                    'polar': {'denominator': [1, 12], 'numerator': [2, 1, 2, 3, 2, 1, 3, 2, 2, 2, 2, 2, 1]}
                }
            }
        ]
    },
    'orbifold': {
        'area': [1, 6],
        'cone_points': [],
        'cross_cap': False,
        'euler_characteristic': [1, 12],
        'generic': {'orbit': 0, 'stabilizer_node': 'n00'},
        'mirror': {
            'arcs': [
                {'orbit': 1, 'side': 0, 'stabilizer_node': 'n02'},
                {'orbit': 1, 'side': 1, 'stabilizer_node': 'n02'},
                {'orbit': 1, 'side': 2, 'stabilizer_node': 'n02'}
            ],
            'corners': [
                {
                    'direction': [Rational(0,1), Rational(0,1), Rational(1,1)],
                    'orbit': 2,
                    'order': 2,
                    'stabilizer_node': 'n06',
                    'vertex': 0
                },
                {
                    'direction': [Rational(1,1), Rational(1,1), Rational(1,1)],
                    'orbit': 3,
                    'order': 3,
                    'stabilizer_node': 'n07',
                    'vertex': 1
                },
                {
                    'direction': [Rational(-1,1), Rational(1,1), Rational(1,1)],
                    'orbit': 3,
                    'order': 3,
                    'stabilizer_node': 'n07',
                    'vertex': 2
                }
            ]
        },
        'orientable': False,
        'orientation_space': {
            'base': 'rotation/T#/orbifold',
            'seifert': {
                'b': -2,
                'base_orientable': True,
                'euler_number': [1, 6],
                'fibers': [
                    {'alpha': 2, 'beta': 1, 'cone_point': 0},
                    {'alpha': 3, 'beta': 2, 'cone_point': 1},
                    {'alpha': 3, 'beta': 2, 'cone_point': 2}
                ],
                'first_homology_order': 3,
                'genus': 0
            },
            'sheets': 2
        },
        'presentation': {
            'generators': [
                {'element': 21, 'side': 0},
                {'element': 19, 'side': 1},
                {'element': 23, 'side': 2}
            ],
            'relators': [
                {'power': 2, 'side': 0, 'word': [[0, 1]]},
                {'power': 2, 'side': 1, 'word': [[1, 1]]},
                {'power': 2, 'side': 2, 'word': [[2, 1]]},
                {'power': 2, 'vertex_class': 0, 'word': [[2, 1], [0, 1]]},
                {'power': 3, 'vertex_class': 1, 'word': [[0, 1], [1, 1]]},
                {'power': 3, 'vertex_class': 2, 'word': [[1, 1], [2, 1]]}
            ]
        },
        'region': {
            'angles': [[1, 2], [1, 3], [1, 3]],
            'contains': {'direction': [Rational(1,1), Rational(2,1), Rational(4,1)], 'element': 0},
            'sides': [
                {
                    'element': 21,
                    'from': 0,
                    'kind': 'mirror',
                    'normal': [Rational(-1,1), Rational(1,1), Rational(0,1)],
                    'partner': 0,
                    'sense': 'same',
                    'to': 1
                },
                {
                    'element': 19,
                    'from': 1,
                    'kind': 'mirror',
                    'normal': [Rational(0,1), Rational(-2,1), Rational(2,1)],
                    'partner': 1,
                    'sense': 'same',
                    'to': 2
                },
                {
                    'element': 23,
                    'from': 2,
                    'kind': 'mirror',
                    'normal': [Rational(1,1), Rational(1,1), Rational(0,1)],
                    'partner': 2,
                    'sense': 'same',
                    'to': 0
                }
            ],
            'vertex_classes': [
                {'angle_sum': [1, 2], 'order': 2, 'stratum': 'corner', 'vertices': [0]},
                {'angle_sum': [1, 3], 'order': 3, 'stratum': 'corner', 'vertices': [1]},
                {'angle_sum': [1, 3], 'order': 3, 'stratum': 'corner', 'vertices': [2]}
            ],
            'vertices': [
                [Rational(0,1), Rational(0,1), Rational(1,1)],
                [Rational(1,1), Rational(1,1), Rational(1,1)],
                [Rational(-1,1), Rational(1,1), Rational(1,1)]
            ]
        },
        'surface': 'disk',
        'symbol': 'rotation/Td#/group/orbifold'
    },
    'permutation_representations': {
        'actions': [
            {
                'class_cycle_types': [[[1, 24]], [[3, 8]], [[2, 12]], [[4, 6]], [[2, 12]]],
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                'degree': 24,
                'fixed_dimension': 3,
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    [1, 2, 0, 8, 9, 4, 11, 6, 10, 5, 3, 7, 14, 18, 19, 16, 23, 13, 17, 12, 21, 22, 20, 15],
                    [2, 0, 1, 10, 5, 9, 7, 11, 3, 4, 8, 6, 19, 17, 12, 23, 15, 18, 13, 14, 22, 20, 21, 16],
                    [3, 6, 9, 4, 0, 8, 10, 2, 11, 7, 1, 5, 22, 15, 16, 19, 21, 12, 20, 13, 23, 14, 17, 18],
                    [4, 10, 7, 0, 3, 11, 1, 9, 5, 2, 6, 8, 17, 19, 21, 13, 14, 22, 23, 15, 18, 16, 12, 20],
                    [5, 8, 11, 2, 10, 6, 0, 4, 9, 1, 7, 3, 18, 14, 20, 17, 12, 21, 16, 23, 13, 15, 19, 22],
                    [6, 9, 3, 11, 7, 0, 5, 10, 1, 8, 4, 2, 16, 20, 13, 21, 18, 15, 12, 22, 14, 17, 23, 19],
                    [7, 4, 10, 6, 11, 2, 9, 8, 0, 3, 5, 1, 15, 22, 17, 20, 13, 23, 19, 21, 12, 18, 16, 14],
                    [8, 11, 5, 9, 1, 10, 3, 0, 7, 6, 2, 4, 20, 16, 23, 12, 22, 14, 21, 18, 15, 19, 13, 17],
                    [9, 3, 6, 1, 8, 7, 2, 5, 4, 0, 11, 10, 13, 12, 22, 18, 19, 20, 15, 16, 17, 23, 14, 21],
                    [10, 7, 4, 5, 2, 3, 8, 1, 6, 11, 0, 9, 21, 23, 15, 14, 20, 19, 22, 17, 16, 12, 18, 13],
                    [11, 5, 8, 7, 6, 1, 4, 3, 2, 10, 9, 0, 23, 21, 18, 22, 17, 16, 14, 20, 19, 13, 15, 12],
                    [12, 16, 18, 19, 14, 20, 15, 17, 22, 13, 23, 21, 9, 0, 8, 2, 3, 5, 6, 1, 7, 10, 4, 11],
                    [13, 19, 15, 16, 22, 17, 18, 20, 14, 12, 21, 23, 0, 9, 4, 6, 1, 7, 2, 3, 5, 11, 8, 10],
                    [14, 23, 17, 12, 19, 21, 16, 13, 20, 18, 15, 22, 5, 1, 10, 0, 8, 4, 11, 2, 6, 3, 9, 7],
                    [15, 13, 19, 21, 17, 12, 20, 23, 16, 22, 14, 18, 3, 7, 0, 10, 6, 2, 9, 4, 8, 5, 11, 1],
                    [16, 18, 12, 22, 13, 14, 21, 15, 23, 20, 19, 17, 8, 6, 1, 3, 11, 0, 5, 9, 10, 4, 7, 2],
                    [17, 14, 23, 15, 21, 18, 13, 22, 12, 19, 20, 16, 2, 4, 5, 7, 0, 11, 1, 10, 9, 6, 3, 8],
                    [18, 12, 16, 23, 20, 13, 17, 21, 19, 14, 22, 15, 1, 5, 9, 11, 2, 6, 0, 8, 4, 7, 10, 3],
                    [19, 15, 13, 14, 12, 22, 23, 18, 21, 17, 16, 20, 4, 2, 3, 1, 10, 9, 7, 0, 11, 8, 5, 6],
                    [20, 22, 21, 18, 23, 15, 12, 14, 13, 16, 17, 19, 6, 8, 7, 5, 9, 10, 3, 11, 0, 2, 1, 4],
                    [21, 20, 22, 17, 15, 16, 14, 19, 18, 23, 13, 12, 11, 10, 6, 4, 5, 3, 8, 7, 1, 0, 2, 9],
                    [22, 21, 20, 13, 16, 23, 19, 12, 17, 15, 18, 14, 7, 3, 11, 9, 4, 8, 10, 6, 2, 1, 0, 5],
                    [23, 17, 14, 20, 18, 19, 22, 16, 15, 21, 12, 13, 10, 11, 2, 8, 7, 1, 4, 5, 3, 9, 6, 0]
                ],
                'seed': [Rational(1,1), Rational(2,1), Rational(4,1)],
                'shape': {'reason': 'depends-on-the-point', 'value': None},
                'subgroup_node': 'n00',
                'uniform_shapes': ['truncated octahedron']
            },
            {
                'class_cycle_types': [[[1, 12]], [[3, 4]], [[2, 6]], [[4, 3]], [[1, 2], [2, 5]]],
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                'degree': 12,
                'fixed_dimension': 2,
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    [1, 2, 0, 8, 9, 4, 11, 6, 10, 5, 3, 7],
                    [2, 0, 1, 10, 5, 9, 7, 11, 3, 4, 8, 6],
                    [3, 6, 9, 4, 0, 8, 10, 2, 11, 7, 1, 5],
                    [4, 10, 7, 0, 3, 11, 1, 9, 5, 2, 6, 8],
                    [5, 8, 11, 2, 10, 6, 0, 4, 9, 1, 7, 3],
                    [6, 9, 3, 11, 7, 0, 5, 10, 1, 8, 4, 2],
                    [7, 4, 10, 6, 11, 2, 9, 8, 0, 3, 5, 1],
                    [8, 11, 5, 9, 1, 10, 3, 0, 7, 6, 2, 4],
                    [9, 3, 6, 1, 8, 7, 2, 5, 4, 0, 11, 10],
                    [10, 7, 4, 5, 2, 3, 8, 1, 6, 11, 0, 9],
                    [11, 5, 8, 7, 6, 1, 4, 3, 2, 10, 9, 0],
                    [6, 5, 0, 7, 11, 3, 9, 1, 10, 2, 4, 8],
                    [2, 7, 9, 5, 10, 1, 0, 3, 11, 6, 8, 4],
                    [11, 4, 1, 6, 7, 8, 5, 2, 3, 0, 9, 10],
                    [9, 2, 7, 8, 1, 6, 3, 4, 5, 10, 11, 0],
                    [5, 0, 6, 10, 2, 11, 8, 9, 4, 3, 7, 1],
                    [1, 11, 4, 9, 8, 0, 2, 10, 6, 7, 3, 5],
                    [0, 6, 5, 4, 3, 2, 1, 8, 7, 11, 10, 9],
                    [7, 9, 2, 11, 6, 10, 4, 0, 8, 1, 5, 3],
                    [3, 10, 8, 0, 4, 9, 6, 11, 2, 5, 1, 7],
                    [8, 3, 10, 1, 9, 5, 11, 7, 0, 4, 2, 6],
                    [10, 8, 3, 2, 5, 4, 7, 6, 1, 9, 0, 11],
                    [4, 1, 11, 3, 0, 7, 10, 5, 9, 8, 6, 2]
                ],
                'seed': [Rational(2,1), Rational(1,1), Rational(2,1)],
                'shape': {'reason': 'depends-on-the-point', 'value': None},
                'subgroup_node': 'n02',
                'uniform_shapes': ['truncated tetrahedron', 'cuboctahedron']
            },
            {
                'class_cycle_types': [[[1, 6]], [[3, 2]], [[1, 2], [2, 2]], [[2, 1], [4, 1]], [[1, 2], [2, 2]]],
                'cosets': [0, 1, 2, 3, 6, 10],
                'degree': 6,
                'fixed_dimension': 1,
                'images': [
                    [0, 1, 2, 3, 4, 5],
                    [1, 2, 0, 4, 5, 3],
                    [2, 0, 1, 5, 3, 4],
                    [3, 4, 0, 2, 5, 1],
                    [2, 5, 3, 0, 1, 4],
                    [1, 4, 5, 2, 0, 3],
                    [4, 0, 3, 5, 1, 2],
                    [3, 2, 5, 4, 0, 1],
                    [4, 5, 1, 0, 3, 2],
                    [0, 3, 4, 1, 2, 5],
                    [5, 3, 2, 1, 4, 0],
                    [5, 1, 4, 3, 2, 0],
                    [5, 2, 3, 4, 1, 0],
                    [5, 4, 1, 2, 3, 0],
                    [3, 0, 4, 5, 2, 1],
                    [1, 5, 4, 0, 2, 3],
                    [2, 3, 5, 1, 0, 4],
                    [4, 3, 0, 1, 5, 2],
                    [3, 5, 2, 0, 4, 1],
                    [4, 1, 5, 3, 0, 2],
                    [2, 1, 0, 3, 5, 4],
                    [0, 2, 1, 4, 3, 5],
                    [1, 0, 2, 5, 4, 3],
                    [0, 4, 3, 2, 1, 5]
                ],
                'seed': [Rational(0,1), Rational(0,1), Rational(1,1)],
                'shape': 'octahedron',
                'subgroup_node': 'n06',
                'uniform_shapes': ['octahedron']
            },
            {
                'class_cycle_types': [[[1, 4]], [[1, 1], [3, 1]], [[2, 2]], [[4, 1]], [[1, 2], [2, 1]]],
                'cosets': [0, 3, 4, 5],
                'degree': 4,
                'fixed_dimension': 1,
                'images': [
                    [0, 1, 2, 3],
                    [0, 3, 1, 2],
                    [0, 2, 3, 1],
                    [1, 2, 0, 3],
                    [2, 0, 1, 3],
                    [3, 0, 2, 1],
                    [1, 3, 2, 0],
                    [2, 1, 3, 0],
                    [3, 1, 0, 2],
                    [1, 0, 3, 2],
                    [2, 3, 0, 1],
                    [3, 2, 1, 0],
                    [2, 3, 1, 0],
                    [3, 2, 0, 1],
                    [1, 2, 3, 0],
                    [3, 0, 1, 2],
                    [2, 0, 3, 1],
                    [1, 3, 0, 2],
                    [2, 1, 0, 3],
                    [3, 1, 2, 0],
                    [0, 2, 1, 3],
                    [0, 1, 3, 2],
                    [0, 3, 2, 1],
                    [1, 0, 2, 3]
                ],
                'seed': [Rational(-1,1), Rational(-1,1), Rational(1,1)],
                'shape': 'tetrahedron',
                'subgroup_node': 'n07',
                'uniform_shapes': ['tetrahedron']
            },
            {
                'class_cycle_types': [[[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]]],
                'cosets': [0],
                'degree': 1,
                'fixed_dimension': 0,
                'images': [[0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0]],
                'seed': [Rational(0,1), Rational(0,1), Rational(0,1)],
                'shape': 'point',
                'subgroup_node': 'n10',
                'uniform_shapes': []
            }
        ],
        'figures': [
            {
                'class_cycle_types': [[[1, 24]], [[3, 8]], [[2, 12]], [[4, 6]], [[2, 12]]],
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
                    [21],
                    [22],
                    [23]
                ],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                'degree': 24,
                'figure': {
                    'kind': 'point',
                    'orbit': 0,
                    'vector': [Rational(1,1), Rational(2,1), Rational(4,1)]
                },
                'hands': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    [12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
                ],
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    [1, 2, 0, 8, 9, 4, 11, 6, 10, 5, 3, 7, 14, 18, 19, 16, 23, 13, 17, 12, 21, 22, 20, 15],
                    [2, 0, 1, 10, 5, 9, 7, 11, 3, 4, 8, 6, 19, 17, 12, 23, 15, 18, 13, 14, 22, 20, 21, 16],
                    [3, 6, 9, 4, 0, 8, 10, 2, 11, 7, 1, 5, 22, 15, 16, 19, 21, 12, 20, 13, 23, 14, 17, 18],
                    [4, 10, 7, 0, 3, 11, 1, 9, 5, 2, 6, 8, 17, 19, 21, 13, 14, 22, 23, 15, 18, 16, 12, 20],
                    [5, 8, 11, 2, 10, 6, 0, 4, 9, 1, 7, 3, 18, 14, 20, 17, 12, 21, 16, 23, 13, 15, 19, 22],
                    [6, 9, 3, 11, 7, 0, 5, 10, 1, 8, 4, 2, 16, 20, 13, 21, 18, 15, 12, 22, 14, 17, 23, 19],
                    [7, 4, 10, 6, 11, 2, 9, 8, 0, 3, 5, 1, 15, 22, 17, 20, 13, 23, 19, 21, 12, 18, 16, 14],
                    [8, 11, 5, 9, 1, 10, 3, 0, 7, 6, 2, 4, 20, 16, 23, 12, 22, 14, 21, 18, 15, 19, 13, 17],
                    [9, 3, 6, 1, 8, 7, 2, 5, 4, 0, 11, 10, 13, 12, 22, 18, 19, 20, 15, 16, 17, 23, 14, 21],
                    [10, 7, 4, 5, 2, 3, 8, 1, 6, 11, 0, 9, 21, 23, 15, 14, 20, 19, 22, 17, 16, 12, 18, 13],
                    [11, 5, 8, 7, 6, 1, 4, 3, 2, 10, 9, 0, 23, 21, 18, 22, 17, 16, 14, 20, 19, 13, 15, 12],
                    [12, 16, 18, 19, 14, 20, 15, 17, 22, 13, 23, 21, 9, 0, 8, 2, 3, 5, 6, 1, 7, 10, 4, 11],
                    [13, 19, 15, 16, 22, 17, 18, 20, 14, 12, 21, 23, 0, 9, 4, 6, 1, 7, 2, 3, 5, 11, 8, 10],
                    [14, 23, 17, 12, 19, 21, 16, 13, 20, 18, 15, 22, 5, 1, 10, 0, 8, 4, 11, 2, 6, 3, 9, 7],
                    [15, 13, 19, 21, 17, 12, 20, 23, 16, 22, 14, 18, 3, 7, 0, 10, 6, 2, 9, 4, 8, 5, 11, 1],
                    [16, 18, 12, 22, 13, 14, 21, 15, 23, 20, 19, 17, 8, 6, 1, 3, 11, 0, 5, 9, 10, 4, 7, 2],
                    [17, 14, 23, 15, 21, 18, 13, 22, 12, 19, 20, 16, 2, 4, 5, 7, 0, 11, 1, 10, 9, 6, 3, 8],
                    [18, 12, 16, 23, 20, 13, 17, 21, 19, 14, 22, 15, 1, 5, 9, 11, 2, 6, 0, 8, 4, 7, 10, 3],
                    [19, 15, 13, 14, 12, 22, 23, 18, 21, 17, 16, 20, 4, 2, 3, 1, 10, 9, 7, 0, 11, 8, 5, 6],
                    [20, 22, 21, 18, 23, 15, 12, 14, 13, 16, 17, 19, 6, 8, 7, 5, 9, 10, 3, 11, 0, 2, 1, 4],
                    [21, 20, 22, 17, 15, 16, 14, 19, 18, 23, 13, 12, 11, 10, 6, 4, 5, 3, 8, 7, 1, 0, 2, 9],
                    [22, 21, 20, 13, 16, 23, 19, 12, 17, 15, 18, 14, 7, 3, 11, 9, 4, 8, 10, 6, 2, 1, 0, 5],
                    [23, 17, 14, 20, 18, 19, 22, 16, 15, 21, 12, 13, 10, 11, 2, 8, 7, 1, 4, 5, 3, 9, 6, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(-10,21), 'size': 1},
                    {'copy': 2, 'cos': Rational(-10,21), 'size': 1},
                    {'copy': 3, 'cos': Rational(-2,7), 'size': 1},
                    {'copy': 4, 'cos': Rational(-2,7), 'size': 1},
                    {'copy': 5, 'cos': Rational(2,21), 'size': 1},
                    {'copy': 6, 'cos': Rational(2,21), 'size': 1},
                    {'copy': 7, 'cos': Rational(2,3), 'size': 1},
                    {'copy': 8, 'cos': Rational(2,3), 'size': 1},
                    {'copy': 9, 'cos': Rational(11,21), 'size': 1},
                    {'copy': 10, 'cos': Rational(-13,21), 'size': 1},
                    {'copy': 11, 'cos': Rational(-19,21), 'size': 1},
                    {'copy': 12, 'cos': Rational(-16,21), 'size': 1},
                    {'copy': 13, 'cos': Rational(-16,21), 'size': 1},
                    {'copy': 14, 'cos': Rational(-4,21), 'size': 1},
                    {'copy': 15, 'cos': Rational(-4,21), 'size': 1},
                    {'copy': 16, 'cos': Rational(-1,21), 'size': 1},
                    {'copy': 17, 'cos': Rational(-1,21), 'size': 1},
                    {'copy': 18, 'cos': Rational(4,7), 'size': 1},
                    {'copy': 19, 'cos': Rational(17,21), 'size': 1},
                    {'copy': 20, 'cos': Rational(-5,7), 'size': 1},
                    {'copy': 21, 'cos': Rational(20,21), 'size': 1},
                    {'copy': 22, 'cos': Rational(-4,21), 'size': 1},
                    {'copy': 23, 'cos': Rational(4,7), 'size': 1}
                ],
                'rank': 24,
                'site_node': 'n00',
                'subgroup_node': 'n00',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(4,1)],
                    [Rational(-4,1), Rational(1,1), Rational(-2,1)],
                    [Rational(2,1), Rational(-4,1), Rational(-1,1)],
                    [Rational(4,1), Rational(-1,1), Rational(-2,1)],
                    [Rational(-2,1), Rational(-4,1), Rational(1,1)],
                    [Rational(-4,1), Rational(-1,1), Rational(2,1)],
                    [Rational(-2,1), Rational(4,1), Rational(-1,1)],
                    [Rational(4,1), Rational(1,1), Rational(2,1)],
                    [Rational(2,1), Rational(4,1), Rational(1,1)],
                    [Rational(-1,1), Rational(-2,1), Rational(4,1)],
                    [Rational(-1,1), Rational(2,1), Rational(-4,1)],
                    [Rational(1,1), Rational(-2,1), Rational(-4,1)],
                    [Rational(-2,1), Rational(1,1), Rational(-4,1)],
                    [Rational(2,1), Rational(-1,1), Rational(-4,1)],
                    [Rational(4,1), Rational(-2,1), Rational(-1,1)],
                    [Rational(-4,1), Rational(-2,1), Rational(1,1)],
                    [Rational(-1,1), Rational(-4,1), Rational(2,1)],
                    [Rational(-1,1), Rational(4,1), Rational(-2,1)],
                    [Rational(4,1), Rational(2,1), Rational(1,1)],
                    [Rational(1,1), Rational(4,1), Rational(2,1)],
                    [Rational(1,1), Rational(-4,1), Rational(-2,1)],
                    [Rational(2,1), Rational(1,1), Rational(4,1)],
                    [Rational(-4,1), Rational(2,1), Rational(-1,1)],
                    [Rational(-2,1), Rational(-1,1), Rational(4,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 12]], [[3, 4]], [[1, 4], [2, 4]], [[2, 2], [4, 2]], [[2, 6]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [
                    [0, 1],
                    [2, 3],
                    [4, 5],
                    [6, 7],
                    [8, 9],
                    [10, 11],
                    [12, 13],
                    [14, 15],
                    [16, 17],
                    [18, 19],
                    [20, 21],
                    [22, 23]
                ],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 6, 10, 12, 14, 15, 16, 17, 21],
                'degree': 12,
                'figure': {'kind': 'line', 'vector': [Rational(1,1), Rational(2,1), Rational(0,1)]},
                'hands': [[0, 1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11]],
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    [1, 2, 0, 4, 5, 3, 7, 10, 9, 11, 6, 8],
                    [2, 0, 1, 5, 3, 4, 10, 6, 11, 8, 7, 9],
                    [3, 4, 0, 2, 5, 1, 8, 9, 10, 11, 6, 7],
                    [2, 5, 3, 0, 1, 4, 10, 11, 6, 7, 8, 9],
                    [1, 4, 5, 2, 0, 3, 7, 9, 10, 6, 11, 8],
                    [4, 0, 3, 5, 1, 2, 9, 6, 11, 7, 8, 10],
                    [3, 2, 5, 4, 0, 1, 8, 10, 9, 6, 11, 7],
                    [4, 5, 1, 0, 3, 2, 9, 11, 6, 8, 7, 10],
                    [0, 3, 4, 1, 2, 5, 6, 8, 7, 10, 9, 11],
                    [5, 3, 2, 1, 4, 0, 11, 8, 7, 9, 10, 6],
                    [5, 1, 4, 3, 2, 0, 11, 7, 8, 10, 9, 6],
                    [6, 9, 7, 10, 8, 11, 0, 4, 2, 3, 1, 5],
                    [6, 10, 8, 9, 7, 11, 0, 2, 4, 1, 3, 5],
                    [7, 11, 10, 6, 9, 8, 1, 5, 0, 4, 2, 3],
                    [8, 6, 10, 11, 9, 7, 3, 0, 5, 4, 2, 1],
                    [9, 7, 6, 8, 11, 10, 4, 1, 3, 5, 0, 2],
                    [10, 7, 11, 8, 6, 9, 2, 1, 3, 0, 5, 4],
                    [7, 6, 9, 11, 10, 8, 1, 0, 5, 2, 4, 3],
                    [10, 8, 6, 7, 11, 9, 2, 3, 1, 5, 0, 4],
                    [9, 8, 11, 7, 6, 10, 4, 3, 1, 0, 5, 2],
                    [11, 9, 8, 10, 7, 6, 5, 4, 2, 1, 3, 0],
                    [8, 11, 9, 6, 10, 7, 3, 5, 0, 2, 4, 1],
                    [11, 10, 7, 9, 8, 6, 5, 2, 4, 3, 1, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(2,5), 'size': 2},
                    {'copy': 2, 'cos': Rational(2,5), 'size': 2},
                    {'copy': 5, 'cos': Rational(3,5), 'size': 1},
                    {'copy': 6, 'cos': Rational(0,1), 'size': 1},
                    {'copy': 7, 'cos': Rational(4,5), 'size': 2},
                    {'copy': 9, 'cos': Rational(1,5), 'size': 2},
                    {'copy': 11, 'cos': Rational(4,5), 'size': 1}
                ],
                'rank': 8,
                'site_node': 'n00',
                'subgroup_node': 'n01',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(0,1)],
                    [Rational(-1,1), Rational(-2,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(-2,1)],
                    [Rational(0,1), Rational(-1,1), Rational(2,1)],
                    [Rational(2,1), Rational(0,1), Rational(-1,1)],
                    [Rational(-2,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(-2,1)],
                    [Rational(0,1), Rational(1,1), Rational(2,1)],
                    [Rational(-2,1), Rational(0,1), Rational(-1,1)],
                    [Rational(2,1), Rational(0,1), Rational(1,1)],
                    [Rational(-1,1), Rational(2,1), Rational(0,1)],
                    [Rational(1,1), Rational(-2,1), Rational(0,1)],
                    [Rational(-2,1), Rational(1,1), Rational(0,1)],
                    [Rational(2,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(-2,1), Rational(-1,1)],
                    [Rational(0,1), Rational(2,1), Rational(1,1)],
                    [Rational(0,1), Rational(-2,1), Rational(1,1)],
                    [Rational(0,1), Rational(2,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(2,1)],
                    [Rational(1,1), Rational(0,1), Rational(-2,1)],
                    [Rational(-1,1), Rational(0,1), Rational(-2,1)],
                    [Rational(1,1), Rational(0,1), Rational(2,1)],
                    [Rational(2,1), Rational(1,1), Rational(0,1)],
                    [Rational(-2,1), Rational(-1,1), Rational(0,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 12]], [[3, 4]], [[2, 6]], [[4, 3]], [[1, 2], [2, 5]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                'degree': 12,
                'figure': {
                    'kind': 'point',
                    'orbit': 1,
                    'vector': [Rational(2,1), Rational(1,1), Rational(2,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    [1, 2, 0, 8, 9, 4, 11, 6, 10, 5, 3, 7],
                    [2, 0, 1, 10, 5, 9, 7, 11, 3, 4, 8, 6],
                    [3, 6, 9, 4, 0, 8, 10, 2, 11, 7, 1, 5],
                    [4, 10, 7, 0, 3, 11, 1, 9, 5, 2, 6, 8],
                    [5, 8, 11, 2, 10, 6, 0, 4, 9, 1, 7, 3],
                    [6, 9, 3, 11, 7, 0, 5, 10, 1, 8, 4, 2],
                    [7, 4, 10, 6, 11, 2, 9, 8, 0, 3, 5, 1],
                    [8, 11, 5, 9, 1, 10, 3, 0, 7, 6, 2, 4],
                    [9, 3, 6, 1, 8, 7, 2, 5, 4, 0, 11, 10],
                    [10, 7, 4, 5, 2, 3, 8, 1, 6, 11, 0, 9],
                    [11, 5, 8, 7, 6, 1, 4, 3, 2, 10, 9, 0],
                    [6, 5, 0, 7, 11, 3, 9, 1, 10, 2, 4, 8],
                    [2, 7, 9, 5, 10, 1, 0, 3, 11, 6, 8, 4],
                    [11, 4, 1, 6, 7, 8, 5, 2, 3, 0, 9, 10],
                    [9, 2, 7, 8, 1, 6, 3, 4, 5, 10, 11, 0],
                    [5, 0, 6, 10, 2, 11, 8, 9, 4, 3, 7, 1],
                    [1, 11, 4, 9, 8, 0, 2, 10, 6, 7, 3, 5],
                    [0, 6, 5, 4, 3, 2, 1, 8, 7, 11, 10, 9],
                    [7, 9, 2, 11, 6, 10, 4, 0, 8, 1, 5, 3],
                    [3, 10, 8, 0, 4, 9, 6, 11, 2, 5, 1, 7],
                    [8, 3, 10, 1, 9, 5, 11, 7, 0, 4, 2, 6],
                    [10, 8, 3, 2, 5, 4, 7, 6, 1, 9, 0, 11],
                    [4, 1, 11, 3, 0, 7, 10, 5, 9, 8, 6, 2]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(-4,9), 'size': 2},
                    {'copy': 2, 'cos': Rational(-4,9), 'size': 2},
                    {'copy': 3, 'cos': Rational(0,1), 'size': 2},
                    {'copy': 7, 'cos': Rational(8,9), 'size': 2},
                    {'copy': 9, 'cos': Rational(-1,9), 'size': 2},
                    {'copy': 10, 'cos': Rational(-7,9), 'size': 1}
                ],
                'rank': 7,
                'site_node': 'n02',
                'subgroup_node': 'n02',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [
                    [Rational(2,1), Rational(1,1), Rational(2,1)],
                    [Rational(-2,1), Rational(2,1), Rational(-1,1)],
                    [Rational(1,1), Rational(-2,1), Rational(-2,1)],
                    [Rational(2,1), Rational(-2,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(-2,1), Rational(2,1)],
                    [Rational(-2,1), Rational(-2,1), Rational(1,1)],
                    [Rational(-1,1), Rational(2,1), Rational(-2,1)],
                    [Rational(2,1), Rational(2,1), Rational(1,1)],
                    [Rational(1,1), Rational(2,1), Rational(2,1)],
                    [Rational(-2,1), Rational(-1,1), Rational(2,1)],
                    [Rational(-2,1), Rational(1,1), Rational(-2,1)],
                    [Rational(2,1), Rational(-1,1), Rational(-2,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 8]], [[1, 2], [3, 2]], [[2, 4]], [[4, 2]], [[2, 4]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5], [6], [7]],
                'copies_per_vertex': 1,
                'cosets': [0, 3, 4, 5, 12, 13, 14, 20],
                'degree': 8,
                'figure': {'kind': 'spin', 'vector': [Rational(1,1), Rational(1,1), Rational(-1,1)]},
                'hands': [[0, 1, 2, 3], [4, 5, 6, 7]],
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7],
                    [0, 3, 1, 2, 6, 4, 5, 7],
                    [0, 2, 3, 1, 5, 6, 4, 7],
                    [1, 2, 0, 3, 7, 5, 4, 6],
                    [2, 0, 1, 3, 6, 5, 7, 4],
                    [3, 0, 2, 1, 4, 6, 7, 5],
                    [1, 3, 2, 0, 4, 7, 5, 6],
                    [2, 1, 3, 0, 5, 7, 6, 4],
                    [3, 1, 0, 2, 7, 4, 6, 5],
                    [1, 0, 3, 2, 5, 4, 7, 6],
                    [2, 3, 0, 1, 7, 6, 5, 4],
                    [3, 2, 1, 0, 6, 7, 4, 5],
                    [4, 5, 6, 7, 1, 0, 3, 2],
                    [5, 4, 7, 6, 0, 1, 2, 3],
                    [6, 4, 5, 7, 3, 0, 2, 1],
                    [5, 7, 6, 4, 1, 2, 0, 3],
                    [4, 7, 5, 6, 3, 1, 0, 2],
                    [6, 5, 7, 4, 0, 2, 3, 1],
                    [4, 6, 7, 5, 0, 3, 1, 2],
                    [5, 6, 4, 7, 2, 0, 1, 3],
                    [7, 4, 6, 5, 1, 3, 2, 0],
                    [7, 6, 5, 4, 3, 2, 1, 0],
                    [7, 5, 4, 6, 2, 1, 3, 0],
                    [6, 7, 4, 5, 2, 3, 0, 1]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(-1,3), 'size': 3},
                    {'copy': 4, 'cos': Rational(1,3), 'size': 3},
                    {'copy': 7, 'cos': Rational(-1,1), 'size': 1}
                ],
                'rank': 4,
                'site_node': 'n07',
                'subgroup_node': 'n03',
                'vertex_shape': 'cube',
                'vertices': [
                    [Rational(1,1), Rational(1,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(-1,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(1,1), Rational(1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(1,1), Rational(-1,1)],
                    [Rational(1,1), Rational(1,1), Rational(1,1)],
                    [Rational(-1,1), Rational(-1,1), Rational(1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 6]], [[3, 2]], [[1, 6]], [[2, 3]], [[2, 3]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0, 1], [2, 3], [4, 5], [4, 5], [0, 1], [2, 3]],
                'copies_per_vertex': 2,
                'cosets': [0, 1, 2, 12, 14, 16],
                'degree': 6,
                'figure': {'kind': 'helix', 'vector': [Rational(0,1), Rational(1,1), Rational(0,1)]},
                'hands': [[0, 1, 2], [3, 4, 5]],
                'images': [
                    [0, 1, 2, 3, 4, 5],
                    [1, 2, 0, 4, 5, 3],
                    [2, 0, 1, 5, 3, 4],
                    [1, 2, 0, 4, 5, 3],
                    [2, 0, 1, 5, 3, 4],
                    [1, 2, 0, 4, 5, 3],
                    [2, 0, 1, 5, 3, 4],
                    [1, 2, 0, 4, 5, 3],
                    [2, 0, 1, 5, 3, 4],
                    [0, 1, 2, 3, 4, 5],
                    [0, 1, 2, 3, 4, 5],
                    [0, 1, 2, 3, 4, 5],
                    [3, 5, 4, 0, 2, 1],
                    [3, 5, 4, 0, 2, 1],
                    [4, 3, 5, 1, 0, 2],
                    [4, 3, 5, 1, 0, 2],
                    [5, 4, 3, 2, 1, 0],
                    [5, 4, 3, 2, 1, 0],
                    [4, 3, 5, 1, 0, 2],
                    [5, 4, 3, 2, 1, 0],
                    [5, 4, 3, 2, 1, 0],
                    [3, 5, 4, 0, 2, 1],
                    [4, 3, 5, 1, 0, 2],
                    [3, 5, 4, 0, 2, 1]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'same_hand': True, 'size': 1},
                    {'copy': 1, 'cos': Rational(0,1), 'same_hand': True, 'size': 1},
                    {'copy': 2, 'cos': Rational(0,1), 'same_hand': True, 'size': 1},
                    {'copy': 3, 'cos': Rational(0,1), 'same_hand': False, 'size': 1},
                    {'copy': 4, 'cos': Rational(1,1), 'same_hand': False, 'size': 1},
                    {'copy': 5, 'cos': Rational(0,1), 'same_hand': False, 'size': 1}
                ],
                'rank': 6,
                'site_node': 'n06',
                'subgroup_node': 'n04',
                'vertex_shape': 'octahedron',
                'vertices': [
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 6]], [[3, 2]], [[1, 2], [2, 2]], [[1, 2], [4, 1]], [[2, 3]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 6, 10],
                'degree': 6,
                'figure': {'kind': 'spin', 'vector': [Rational(0,1), Rational(0,1), Rational(1,1)]},
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5],
                    [1, 2, 0, 4, 5, 3],
                    [2, 0, 1, 5, 3, 4],
                    [3, 4, 0, 2, 5, 1],
                    [2, 5, 3, 0, 1, 4],
                    [1, 4, 5, 2, 0, 3],
                    [4, 0, 3, 5, 1, 2],
                    [3, 2, 5, 4, 0, 1],
                    [4, 5, 1, 0, 3, 2],
                    [0, 3, 4, 1, 2, 5],
                    [5, 3, 2, 1, 4, 0],
                    [5, 1, 4, 3, 2, 0],
                    [0, 4, 1, 2, 3, 5],
                    [0, 2, 3, 4, 1, 5],
                    [1, 5, 2, 0, 4, 3],
                    [3, 0, 2, 5, 4, 1],
                    [4, 1, 0, 3, 5, 2],
                    [2, 1, 5, 3, 0, 4],
                    [1, 0, 4, 5, 2, 3],
                    [2, 3, 0, 1, 5, 4],
                    [4, 3, 5, 1, 0, 2],
                    [5, 4, 3, 2, 1, 0],
                    [3, 5, 4, 0, 2, 1],
                    [5, 2, 1, 4, 3, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(0,1), 'size': 4},
                    {'copy': 5, 'cos': Rational(-1,1), 'size': 1}
                ],
                'rank': 3,
                'site_node': 'n06',
                'subgroup_node': 'n05',
                'vertex_shape': 'octahedron',
                'vertices': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 6]], [[3, 2]], [[1, 2], [2, 2]], [[2, 1], [4, 1]], [[1, 2], [2, 2]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 6, 10],
                'degree': 6,
                'figure': {
                    'kind': 'point',
                    'orbit': 2,
                    'vector': [Rational(0,1), Rational(0,1), Rational(1,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5],
                    [1, 2, 0, 4, 5, 3],
                    [2, 0, 1, 5, 3, 4],
                    [3, 4, 0, 2, 5, 1],
                    [2, 5, 3, 0, 1, 4],
                    [1, 4, 5, 2, 0, 3],
                    [4, 0, 3, 5, 1, 2],
                    [3, 2, 5, 4, 0, 1],
                    [4, 5, 1, 0, 3, 2],
                    [0, 3, 4, 1, 2, 5],
                    [5, 3, 2, 1, 4, 0],
                    [5, 1, 4, 3, 2, 0],
                    [5, 2, 3, 4, 1, 0],
                    [5, 4, 1, 2, 3, 0],
                    [3, 0, 4, 5, 2, 1],
                    [1, 5, 4, 0, 2, 3],
                    [2, 3, 5, 1, 0, 4],
                    [4, 3, 0, 1, 5, 2],
                    [3, 5, 2, 0, 4, 1],
                    [4, 1, 5, 3, 0, 2],
                    [2, 1, 0, 3, 5, 4],
                    [0, 2, 1, 4, 3, 5],
                    [1, 0, 2, 5, 4, 3],
                    [0, 4, 3, 2, 1, 5]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(0,1), 'size': 4},
                    {'copy': 5, 'cos': Rational(-1,1), 'size': 1}
                ],
                'rank': 3,
                'site_node': 'n06',
                'subgroup_node': 'n06',
                'vertex_shape': 'octahedron',
                'vertices': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 4]], [[1, 1], [3, 1]], [[2, 2]], [[4, 1]], [[1, 2], [2, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3]],
                'copies_per_vertex': 1,
                'cosets': [0, 3, 4, 5],
                'degree': 4,
                'figure': {
                    'kind': 'point',
                    'orbit': 3,
                    'vector': [Rational(-1,1), Rational(-1,1), Rational(1,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3],
                    [0, 3, 1, 2],
                    [0, 2, 3, 1],
                    [1, 2, 0, 3],
                    [2, 0, 1, 3],
                    [3, 0, 2, 1],
                    [1, 3, 2, 0],
                    [2, 1, 3, 0],
                    [3, 1, 0, 2],
                    [1, 0, 3, 2],
                    [2, 3, 0, 1],
                    [3, 2, 1, 0],
                    [2, 3, 1, 0],
                    [3, 2, 0, 1],
                    [1, 2, 3, 0],
                    [3, 0, 1, 2],
                    [2, 0, 3, 1],
                    [1, 3, 0, 2],
                    [2, 1, 0, 3],
                    [3, 1, 2, 0],
                    [0, 2, 1, 3],
                    [0, 1, 3, 2],
                    [0, 3, 2, 1],
                    [1, 0, 2, 3]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(-1,3), 'size': 3}
                ],
                'rank': 2,
                'site_node': 'n07',
                'subgroup_node': 'n07',
                'vertex_shape': 'tetrahedron',
                'vertices': [
                    [Rational(-1,1), Rational(-1,1), Rational(1,1)],
                    [Rational(1,1), Rational(1,1), Rational(1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(1,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 3]], [[3, 1]], [[1, 3]], [[1, 1], [2, 1]], [[1, 1], [2, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0, 1], [2, 3], [4, 5]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2],
                'degree': 3,
                'figure': {'kind': 'line', 'vector': [Rational(0,1), Rational(0,1), Rational(1,1)]},
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2],
                    [1, 2, 0],
                    [2, 0, 1],
                    [1, 2, 0],
                    [2, 0, 1],
                    [1, 2, 0],
                    [2, 0, 1],
                    [1, 2, 0],
                    [2, 0, 1],
                    [0, 1, 2],
                    [0, 1, 2],
                    [0, 1, 2],
                    [0, 2, 1],
                    [0, 2, 1],
                    [1, 0, 2],
                    [1, 0, 2],
                    [2, 1, 0],
                    [2, 1, 0],
                    [1, 0, 2],
                    [2, 1, 0],
                    [2, 1, 0],
                    [0, 2, 1],
                    [1, 0, 2],
                    [0, 2, 1]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(0,1), 'size': 2}
                ],
                'rank': 2,
                'site_node': 'n06',
                'subgroup_node': 'n08',
                'vertex_shape': 'octahedron',
                'vertices': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 2]], [[1, 2]], [[1, 2]], [[2, 1]], [[2, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    [12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
                ],
                'copies_per_vertex': 1,
                'cosets': [0, 12],
                'degree': 2,
                'figure': {
                    'kind': 'polyhedron',
                    'points': [
                        [Rational(1,1), Rational(2,1), Rational(0,1)],
                        [Rational(0,1), Rational(1,1), Rational(-2,1)],
                        [Rational(2,1), Rational(0,1), Rational(-1,1)],
                        [Rational(0,1), Rational(-1,1), Rational(-2,1)],
                        [Rational(-2,1), Rational(0,1), Rational(1,1)],
                        [Rational(0,1), Rational(-1,1), Rational(2,1)],
                        [Rational(-2,1), Rational(0,1), Rational(-1,1)],
                        [Rational(0,1), Rational(1,1), Rational(2,1)],
                        [Rational(2,1), Rational(0,1), Rational(1,1)],
                        [Rational(-1,1), Rational(-2,1), Rational(0,1)],
                        [Rational(-1,1), Rational(2,1), Rational(0,1)],
                        [Rational(1,1), Rational(-2,1), Rational(0,1)]
                    ],
                    'shape': {'reason': 'not-a-named-shape', 'value': None},
                    'vector': [Rational(1,1), Rational(2,1), Rational(0,1)]
                },
                'hands': [[0], [1]],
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
                    [1, 0],
                    [1, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'shared_vertices': 12, 'size': 1},
                    {'copy': 1, 'shared_vertices': 0, 'size': 1}
                ],
                'rank': 2,
                'site_node': 'n00',
                'subgroup_node': 'n09',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(-2,1)],
                    [Rational(2,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(-2,1)],
                    [Rational(-2,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(2,1)],
                    [Rational(-2,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(2,1)],
                    [Rational(2,1), Rational(0,1), Rational(1,1)],
                    [Rational(-1,1), Rational(-2,1), Rational(0,1)],
                    [Rational(-1,1), Rational(2,1), Rational(0,1)],
                    [Rational(1,1), Rational(-2,1), Rational(0,1)],
                    [Rational(-2,1), Rational(1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(2,1)],
                    [Rational(0,1), Rational(2,1), Rational(1,1)],
                    [Rational(1,1), Rational(0,1), Rational(2,1)],
                    [Rational(0,1), Rational(-2,1), Rational(-1,1)],
                    [Rational(1,1), Rational(0,1), Rational(-2,1)],
                    [Rational(0,1), Rational(-2,1), Rational(1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(-2,1)],
                    [Rational(0,1), Rational(2,1), Rational(-1,1)],
                    [Rational(2,1), Rational(-1,1), Rational(0,1)],
                    [Rational(-2,1), Rational(-1,1), Rational(0,1)],
                    [Rational(2,1), Rational(1,1), Rational(0,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0]],
                'copies_per_vertex': 1,
                'cosets': [0],
                'degree': 1,
                'figure': {
                    'kind': 'point',
                    'orbit': 4,
                    'vector': [Rational(0,1), Rational(0,1), Rational(0,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [[0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0]],
                'pair_classes': [{'copy': 0, 'size': 1}],
                'rank': 1,
                'site_node': 'n10',
                'subgroup_node': 'n10',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [[Rational(0,1), Rational(0,1), Rational(0,1)]]
            }
        ],
        'marks': {
            'columns': ['n00', 'n01', 'n02', 'n03', 'n04', 'n05', 'n06', 'n07', 'n08', 'n09', 'n10'],
            'rows': [
                [24, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                [12, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                [12, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0],
                [8, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0],
                [6, 6, 0, 0, 6, 0, 0, 0, 0, 0, 0],
                [6, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0],
                [6, 2, 2, 0, 0, 0, 2, 0, 0, 0, 0],
                [4, 0, 2, 1, 0, 0, 0, 1, 0, 0, 0],
                [3, 3, 1, 0, 3, 1, 1, 0, 1, 0, 0],
                [2, 2, 0, 2, 2, 0, 0, 0, 0, 2, 0],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ]
        }
    },
    'schema': 'point-group-atlas/group/1',
    'subduction_basis': {
        'allowed_m': {
            'modulus': 4,
            'residues': [
                {'even': [0], 'irrep': 'A_1', 'irrep_id': 'A1', 'odd': [2]},
                {'even': [2], 'irrep': 'A_2', 'irrep_id': 'A2', 'odd': [0]},
                {'even': [0, 2], 'irrep': 'E', 'irrep_id': 'E', 'odd': [0, 2]},
                {'even': [0, 1, 3], 'irrep': 'T_1', 'irrep_id': 'T1', 'odd': [1, 2, 3]},
                {'even': [1, 2, 3], 'irrep': 'T_2', 'irrep_id': 'T2', 'odd': [0, 1, 3]}
            ]
        },
        'computed_from': {
            'group': 'O',
            'intertwiner': {
                'l_even': {},
                'l_odd': {'E': [[Rational(1,1), Rational(0,1)], [Rational(0,1), Rational(-1,1)]]}
            },
            'l_even': {'A_1': 'A_1', 'A_2': 'A_2', 'E': 'E', 'T_1': 'T_1', 'T_2': 'T_2'},
            'l_odd': {'A_1': 'A_2', 'A_2': 'A_1', 'E': 'E', 'T_1': 'T_2', 'T_2': 'T_1'}
        },
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 51,
            'blocks': [
                {
                    'J': 0,
                    'dim': 1,
                    'display': 'A_{1}',
                    'irrep': 'A_1',
                    'kappa': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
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
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 2,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -1, 'q': [1, 1]}, {'m': 1, 'q': [1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [{'e': Rational(1,1), 'm': -1}, {'e': Rational(-1,1), 'm': 1}],
                            'mu': 2
                        },
                        {
                            'components': [{'m': -2, 'q': [1, 1]}, {'m': 2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'display': 'A_{1}',
                    'irrep': 'A_1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [{'m': -2, 'q': [1, 1]}, {'m': 2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -3},
                                {'e': Rational(5,1), 'm': -1},
                                {'e': Rational(-5,1), 'm': 1},
                                {'e': Rational(-1,1), 'm': 3}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -3, 'q': [1, 1]},
                                {'m': -1, 'q': [-5, 1]},
                                {'m': 1, 'q': [-5, 1]},
                                {'m': 3, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [{'e': Rational(-1,1), 'm': -2}, {'e': Rational(-1,1), 'm': 2}],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 3,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'J': 4,
                    'dim': 1,
                    'display': 'A_{1}',
                    'irrep': 'A_1',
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
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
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
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-10,1), 'm': 0},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 4,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -3, 'q': [1, 1]},
                                {'m': -1, 'q': [-1, 1]},
                                {'m': 1, 'q': [-1, 1]},
                                {'m': 3, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -3},
                                {'e': Rational(-1,1), 'm': -1},
                                {'e': Rational(1,1), 'm': 1},
                                {'e': Rational(1,1), 'm': 3}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [{'m': -2, 'q': [1, 1]}, {'m': 2, 'q': [-1, 1]}],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 5,
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -4},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-1,1), 'm': 4}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -4},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(1,1), 'm': 4}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 5,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -5},
                                {'e': Rational(3,1), 'm': -3},
                                {'e': Rational(-14,1), 'm': -1},
                                {'e': Rational(14,1), 'm': 1},
                                {'e': Rational(-3,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 5}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -5, 'q': [1, 1]},
                                {'m': -3, 'q': [-3, 1]},
                                {'m': -1, 'q': [-14, 1]},
                                {'m': 1, 'q': [-14, 1]},
                                {'m': 3, 'q': [-3, 1]},
                                {'m': 5, 'q': [1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [{'e': Rational(-1,1), 'm': -2}, {'e': Rational(-1,1), 'm': 2}],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 5,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'J': 6,
                    'dim': 1,
                    'display': 'A_{1}',
                    'irrep': 'A_1',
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
                    'dim': 1,
                    'display': 'A_{2}',
                    'irrep': 'A_2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': Rational(-33,1), 'm': -2},
                                {'e': Rational(-33,1), 'm': 2},
                                {'e': Rational(1,1), 'm': 6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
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
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {'e': (Rational(-15,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {
                                    'e': (Rational(-56,1)*exp(2*pi*I*Rational(1,12)) + Rational(28,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {'e': (Rational(-15,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {
                                    'e': (Rational(-4,1)*exp(2*pi*I*Rational(1,12)) + Rational(2,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -5, 'q': [1, 1]},
                                {'m': -1, 'q': [11, 1]},
                                {'m': 1, 'q': [11, 1]},
                                {'m': 5, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -5},
                                {'e': Rational(11,1), 'm': -1},
                                {'e': Rational(-11,1), 'm': 1},
                                {'e': Rational(-1,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [3, 1]},
                                {'m': -2, 'q': [55, 1]},
                                {'m': 2, 'q': [-55, 1]},
                                {'m': 6, 'q': [-3, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'m': -5, 'q': [3, 1]},
                                {'m': -3, 'q': [-17, 1]},
                                {'m': -1, 'q': [-18, 1]},
                                {'m': 1, 'q': [-18, 1]},
                                {'m': 3, 'q': [-17, 1]},
                                {'m': 5, 'q': [3, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(3,1), 'm': -5},
                                {'e': Rational(17,1), 'm': -3},
                                {'e': Rational(-18,1), 'm': -1},
                                {'e': Rational(18,1), 'm': 1},
                                {'e': Rational(-17,1), 'm': 3},
                                {'e': Rational(-3,1), 'm': 5}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -2, 'q': [-27, 1]},
                                {'m': 2, 'q': [27, 1]},
                                {'m': 6, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'display': 'A_{1}',
                    'irrep': 'A_1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -2, 'q': [13, 1]},
                                {'m': 2, 'q': [-13, 1]},
                                {'m': 6, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(8,1)*exp(2*pi*I*Rational(1,12)) + Rational(-4,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {'e': (Rational(-11,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {'e': (Rational(11,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {
                                    'e': (Rational(-8,1)*exp(2*pi*I*Rational(1,12)) + Rational(4,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(-8,1)*exp(2*pi*I*Rational(1,12)) + Rational(4,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {'e': (Rational(-11,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {'e': (Rational(11,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {
                                    'e': (Rational(8,1)*exp(2*pi*I*Rational(1,12)) + Rational(-4,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -7},
                                {'e': Rational(-26,1), 'm': -3},
                                {'e': Rational(39,1), 'm': -1},
                                {'e': Rational(-39,1), 'm': 1},
                                {'e': Rational(26,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -7, 'q': [1, 1]},
                                {'m': -3, 'q': [-26, 1]},
                                {'m': -1, 'q': [-39, 1]},
                                {'m': 1, 'q': [-39, 1]},
                                {'m': 3, 'q': [-26, 1]},
                                {'m': 7, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -6},
                                {'e': Rational(-65,1), 'm': -2},
                                {'e': Rational(-65,1), 'm': 2},
                                {'e': Rational(1,1), 'm': 6}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -7},
                                {'e': Rational(21,1), 'm': -5},
                                {'e': Rational(121,1), 'm': -3},
                                {'e': Rational(165,1), 'm': -1},
                                {'e': Rational(-165,1), 'm': 1},
                                {'e': Rational(-121,1), 'm': 3},
                                {'e': Rational(-21,1), 'm': 5},
                                {'e': Rational(-1,1), 'm': 7}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -7, 'q': [1, 1]},
                                {'m': -5, 'q': [-21, 1]},
                                {'m': -3, 'q': [121, 1]},
                                {'m': -1, 'q': [-165, 1]},
                                {'m': 1, 'q': [-165, 1]},
                                {'m': 3, 'q': [121, 1]},
                                {'m': 5, 'q': [-21, 1]},
                                {'m': 7, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-5,1), 'm': -6},
                                {'e': Rational(-11,1), 'm': -2},
                                {'e': Rational(-11,1), 'm': 2},
                                {'e': Rational(-5,1), 'm': 6}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'J': 8,
                    'dim': 1,
                    'display': 'A_{1}',
                    'irrep': 'A_1',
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
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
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
                        },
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
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -8
                                },
                                {'e': (Rational(-192,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(728,1)*exp(2*pi*I*Rational(1,12)) + Rational(-364,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {
                                    'e': (Rational(-1716,1)*exp(2*pi*I*Rational(1,12)) + Rational(858,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {
                                    'e': (Rational(728,1)*exp(2*pi*I*Rational(1,12)) + Rational(-364,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(-192,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 8
                                }
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -8
                                },
                                {'e': (Rational(192,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(728,1)*exp(2*pi*I*Rational(1,12)) + Rational(-364,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {
                                    'e': (Rational(-1716,1)*exp(2*pi*I*Rational(1,12)) + Rational(858,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {
                                    'e': (Rational(728,1)*exp(2*pi*I*Rational(1,12)) + Rational(-364,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(192,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {
                                    'e': (Rational(2,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 8
                                }
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -7, 'q': [1, 1]},
                                {'m': -3, 'q': [14, 1]},
                                {'m': -1, 'q': [-15, 1]},
                                {'m': 1, 'q': [-15, 1]},
                                {'m': 3, 'q': [14, 1]},
                                {'m': 7, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -7},
                                {'e': Rational(-14,1), 'm': -3},
                                {'e': Rational(-15,1), 'm': -1},
                                {'e': Rational(15,1), 'm': 1},
                                {'e': Rational(14,1), 'm': 3},
                                {'e': Rational(1,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [5, 1]},
                                {'m': -2, 'q': [49, 1]},
                                {'m': 2, 'q': [-49, 1]},
                                {'m': 6, 'q': [-5, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'m': -7, 'q': [5, 1]},
                                {'m': -5, 'q': [-109, 1]},
                                {'m': -3, 'q': [-39, 1]},
                                {'m': -1, 'q': [143, 1]},
                                {'m': 1, 'q': [143, 1]},
                                {'m': 3, 'q': [-39, 1]},
                                {'m': 5, 'q': [-109, 1]},
                                {'m': 7, 'q': [5, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-5,1), 'm': -7},
                                {'e': Rational(-109,1), 'm': -5},
                                {'e': Rational(39,1), 'm': -3},
                                {'e': Rational(143,1), 'm': -1},
                                {'e': Rational(-143,1), 'm': 1},
                                {'e': Rational(-39,1), 'm': 3},
                                {'e': Rational(109,1), 'm': 5},
                                {'e': Rational(5,1), 'm': 7}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -6, 'q': [21, 1]},
                                {'m': -2, 'q': [-143, 1]},
                                {'m': 2, 'q': [143, 1]},
                                {'m': 6, 'q': [-21, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'display': 'A_{1}',
                    'irrep': 'A_1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -6, 'q': [1, 1]},
                                {'m': -2, 'q': [-3, 1]},
                                {'m': 2, 'q': [3, 1]},
                                {'m': 6, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'display': 'A_{2}',
                    'irrep': 'A_2',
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
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -8},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(14,1), 'm': -4},
                                {'e': (Rational(26,1) + Rational(52,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': (Rational(-26,1) + Rational(-52,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(-14,1), 'm': 4},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(-1,1), 'm': 8}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -8},
                                {'e': (Rational(2,1) + Rational(4,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(-14,1), 'm': -4},
                                {'e': (Rational(26,1) + Rational(52,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': (Rational(-26,1) + Rational(-52,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(14,1), 'm': 4},
                                {'e': (Rational(-2,1) + Rational(-4,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(1,1), 'm': 8}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(-15,1), 'm': -5},
                                {'e': Rational(77,1), 'm': -3},
                                {'e': Rational(-165,1), 'm': -1},
                                {'e': Rational(165,1), 'm': 1},
                                {'e': Rational(-77,1), 'm': 3},
                                {'e': Rational(15,1), 'm': 5},
                                {'e': Rational(-1,1), 'm': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -9, 'q': [1, 1]},
                                {'m': -5, 'q': [-15, 1]},
                                {'m': -3, 'q': [-77, 1]},
                                {'m': -1, 'q': [-165, 1]},
                                {'m': 1, 'q': [-165, 1]},
                                {'m': 3, 'q': [-77, 1]},
                                {'m': 5, 'q': [-15, 1]},
                                {'m': 9, 'q': [1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -6},
                                {'e': Rational(-63,1), 'm': -2},
                                {'e': Rational(-63,1), 'm': 2},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(167,1), 'm': -7},
                                {'e': Rational(820,1), 'm': -5},
                                {'e': Rational(-1092,1), 'm': -3},
                                {'e': Rational(-2002,1), 'm': -1},
                                {'e': Rational(2002,1), 'm': 1},
                                {'e': Rational(1092,1), 'm': 3},
                                {'e': Rational(-820,1), 'm': 5},
                                {'e': Rational(-167,1), 'm': 7},
                                {'e': Rational(-1,1), 'm': 9}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'m': -9, 'q': [1, 1]},
                                {'m': -7, 'q': [-167, 1]},
                                {'m': -5, 'q': [820, 1]},
                                {'m': -3, 'q': [1092, 1]},
                                {'m': -1, 'q': [-2002, 1]},
                                {'m': 1, 'q': [-2002, 1]},
                                {'m': 3, 'q': [1092, 1]},
                                {'m': 5, 'q': [820, 1]},
                                {'m': 7, 'q': [-167, 1]},
                                {'m': 9, 'q': [1, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 2
                        },
                        {
                            'components': [
                                {'e': Rational(-21,1), 'm': -6},
                                {'e': Rational(13,1), 'm': -2},
                                {'e': Rational(13,1), 'm': 2},
                                {'e': Rational(-21,1), 'm': 6}
                            ],
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'J': 10,
                    'dim': 1,
                    'display': 'A_{1}',
                    'irrep': 'A_1',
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
                    'dim': 1,
                    'display': 'A_{2}',
                    'irrep': 'A_2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -10},
                                {'e': Rational(-19,1), 'm': -6},
                                {'e': Rational(-494,1), 'm': -2},
                                {'e': Rational(-494,1), 'm': 2},
                                {'e': Rational(-19,1), 'm': 6},
                                {'e': Rational(1,1), 'm': 10}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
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
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -10},
                                {'e': (Rational(-5,1)*exp(2*pi*I*Rational(1,4))), 'm': -6},
                                {
                                    'e': (Rational(-160,1)*exp(2*pi*I*Rational(1,12)) + Rational(80,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': -4
                                },
                                {'e': (Rational(-250,1)*exp(2*pi*I*Rational(1,4))), 'm': -2},
                                {
                                    'e': (Rational(-704,1)*exp(2*pi*I*Rational(1,12)) + Rational(352,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 0
                                },
                                {'e': (Rational(-250,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {
                                    'e': (Rational(-160,1)*exp(2*pi*I*Rational(1,12)) + Rational(80,1)*exp(2*pi*I*Rational(3,12))),
                                    'm': 4
                                },
                                {'e': (Rational(-5,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': 10}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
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
                        },
                        {
                            'components': [
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'm': -10},
                                {'e': Rational(-394,1), 'm': -8},
                                {'e': (Rational(-1581,1) + Rational(-3162,1)*exp(2*pi*I*Rational(1,3))), 'm': -6},
                                {'e': Rational(4488,1), 'm': -4},
                                {'e': (Rational(1326,1) + Rational(2652,1)*exp(2*pi*I*Rational(1,3))), 'm': -2},
                                {'e': Rational(-9724,1), 'm': 0},
                                {'e': (Rational(1326,1) + Rational(2652,1)*exp(2*pi*I*Rational(1,3))), 'm': 2},
                                {'e': Rational(4488,1), 'm': 4},
                                {'e': (Rational(-1581,1) + Rational(-3162,1)*exp(2*pi*I*Rational(1,3))), 'm': 6},
                                {'e': Rational(-394,1), 'm': 8},
                                {'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))), 'm': 10}
                            ],
                            'mu': 2
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'dim': 3,
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
                    'kappa': 1,
                    'vectors': [
                        {
                            'components': [
                                {'m': -9, 'q': [1, 1]},
                                {'m': -3, 'q': [-114, 1]},
                                {'m': -1, 'q': [-95, 1]},
                                {'m': 1, 'q': [-95, 1]},
                                {'m': 3, 'q': [-114, 1]},
                                {'m': 9, 'q': [1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(1,1), 'm': -9},
                                {'e': Rational(114,1), 'm': -3},
                                {'e': Rational(-95,1), 'm': -1},
                                {'e': Rational(95,1), 'm': 1},
                                {'e': Rational(-114,1), 'm': 3},
                                {'e': Rational(-1,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -10, 'q': [13, 1]},
                                {'m': -6, 'q': [-513, 1]},
                                {'m': -2, 'q': [-2622, 1]},
                                {'m': 2, 'q': [2622, 1]},
                                {'m': 6, 'q': [513, 1]},
                                {'m': 10, 'q': [-13, 1]}
                            ],
                            'factor': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
                    'kappa': 2,
                    'vectors': [
                        {
                            'components': [
                                {'m': -9, 'q': [91, 1]},
                                {'m': -7, 'q': [2399, 1]},
                                {'m': -3, 'q': [-5576, 1]},
                                {'m': -1, 'q': [22542, 1]},
                                {'m': 1, 'q': [22542, 1]},
                                {'m': 3, 'q': [-5576, 1]},
                                {'m': 7, 'q': [2399, 1]},
                                {'m': 9, 'q': [91, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(91,1), 'm': -9},
                                {'e': Rational(-2399,1), 'm': -7},
                                {'e': Rational(5576,1), 'm': -3},
                                {'e': Rational(22542,1), 'm': -1},
                                {'e': Rational(-22542,1), 'm': 1},
                                {'e': Rational(-5576,1), 'm': 3},
                                {'e': Rational(2399,1), 'm': 7},
                                {'e': Rational(-91,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -10, 'q': [19, 1]},
                                {'m': -6, 'q': [2941, 1]},
                                {'m': -2, 'q': [-3094, 1]},
                                {'m': 2, 'q': [3094, 1]},
                                {'m': 6, 'q': [-2941, 1]},
                                {'m': 10, 'q': [-19, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
                    'kappa': 3,
                    'vectors': [
                        {
                            'components': [
                                {'m': -9, 'q': [5, 1]},
                                {'m': -7, 'q': [-35, 1]},
                                {'m': -5, 'q': [132, 1]},
                                {'m': -3, 'q': [20, 1]},
                                {'m': -1, 'q': [390, 1]},
                                {'m': 1, 'q': [390, 1]},
                                {'m': 3, 'q': [20, 1]},
                                {'m': 5, 'q': [132, 1]},
                                {'m': 7, 'q': [-35, 1]},
                                {'m': 9, 'q': [5, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(5,1), 'm': -9},
                                {'e': Rational(35,1), 'm': -7},
                                {'e': Rational(132,1), 'm': -5},
                                {'e': Rational(-20,1), 'm': -3},
                                {'e': Rational(390,1), 'm': -1},
                                {'e': Rational(-390,1), 'm': 1},
                                {'e': Rational(20,1), 'm': 3},
                                {'e': Rational(-132,1), 'm': 5},
                                {'e': Rational(-35,1), 'm': 7},
                                {'e': Rational(-5,1), 'm': 9}
                            ],
                            'mu': 2
                        },
                        {
                            'components': [
                                {'m': -10, 'q': [1, 1]},
                                {'m': -6, 'q': [-5, 1]},
                                {'m': -2, 'q': [650, 1]},
                                {'m': 2, 'q': [-650, 1]},
                                {'m': 6, 'q': [5, 1]},
                                {'m': 10, 'q': [-1, 1]}
                            ],
                            'factor': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                            'mu': 3
                        }
                    ]
                }
            ],
            'vector_count': 121
        },
        'full_set': {
            'J_max': 60,
            'block_count': 1551,
            'location': 'data/symmetry_adapted_bases/Td/',
            'release': 'Td_J011-J060.tar',
            'vector_count': 3721
        },
        'generating_function': {
            'denominator': [3, 4],
            'numerators': [
                {'coefficients': [1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                {'coefficients': [0, 0, 0, 0, 0, 0, 1], 'irrep': 'A_2', 'irrep_id': 'A2'},
                {'coefficients': [0, 0, 1, 0, 1], 'irrep': 'E', 'irrep_id': 'E'},
                {'coefficients': [0, 0, 0, 1, 1, 1], 'irrep': 'T_1', 'irrep_id': 'T1'},
                {'coefficients': [0, 1, 1, 1], 'irrep': 'T_2', 'irrep_id': 'T2'}
            ]
        },
        'status': 'enumerated'
    },
    'subduction_embeddings': {
        'alternative_table_count': 0,
        'count': 11,
        'embeddings': [
            {
                'class_size': 1,
                'elements': [0],
                'id': 'n00',
                'monomorphism': {'count': 1, 'determined': True, 'distinct_subductions': 1, 'map': [0], 'setting': []},
                'normal': True,
                'normalizer_order': 24,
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
                        'irrep': 'E',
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
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 3,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [{'irrep': 'A', 'multiplicity': 3}]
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
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 3,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [{'irrep': 'A', 'multiplicity': 3}]
                    }
                ],
                'subgroup': {'index': 24, 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
            },
            {
                'class_size': 3,
                'elements': [0, 9],
                'id': 'n01',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 9],
                    'setting': [
                        {'g_class': 'C2', 'g_index': 9, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer_order': 8,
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
                        'irrep': 'E',
                        'terms': [{'irrep': 'A', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'unique'
                            },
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
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'unique'
                            },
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
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 2}]
                    }
                ],
                'subgroup': {'index': 12, 'o3_class': 'C2', 'order': 2, 'schoenflies': 'C_2'},
                'transversal': [0, 1, 2, 4, 5, 10, 12, 14, 15, 16, 17, 21]
            },
            {
                'class_size': 6,
                'elements': [0, 18],
                'id': 'n02',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 18],
                    'setting': [
                        {
                            'g_class': 'sd',
                            'g_index': 18,
                            'g_symbol': 'sigma_d',
                            'h_index': 1,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': False,
                'normalizer_order': 4,
                'subduction': [
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'Ap',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A1',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'App',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A2',
                        'terms': [{'irrep': 'App', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'Ap',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'App',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}, {'irrep': 'App', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'Ap',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 3}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'App',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 3}]}
                                ],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'App',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}, {'irrep': 'App', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'Ap',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 3}]}
                                ],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'Ap',
                                'kappa': 2,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'projection'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'App',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 3}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 2}, {'irrep': 'App', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 12, 'o3_class': 'C1v', 'order': 2, 'schoenflies': 'C_1v'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
            },
            {
                'class_size': 4,
                'elements': [0, 1, 2],
                'id': 'n03',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2],
                    'setting': [
                        {'g_class': 'C3', 'g_index': 1, 'g_symbol': 'C_3', 'h_index': 1, 'h_symbol': 'C_3'}
                    ]
                },
                'normal': False,
                'normalizer_order': 6,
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
                        'irrep': 'E',
                        'terms': [{'irrep': '1E1', 'multiplicity': 1}, {'irrep': '2E1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(3,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': Rational(1,1), 'i': 2},
                                            {'e': Rational(-1,1), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(3,1),
                                'irrep': '1E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2},
                                            {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(3,1),
                                'irrep': '2E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [
                            {'irrep': 'A', 'multiplicity': 1},
                            {'irrep': '1E1', 'multiplicity': 1},
                            {'irrep': '2E1', 'multiplicity': 1}
                        ]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(3,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': Rational(1,1), 'i': 2},
                                            {'e': Rational(-1,1), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(3,1),
                                'irrep': '1E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2},
                                            {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(3,1),
                                'irrep': '2E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [
                            {'irrep': 'A', 'multiplicity': 1},
                            {'irrep': '1E1', 'multiplicity': 1},
                            {'irrep': '2E1', 'multiplicity': 1}
                        ]
                    }
                ],
                'subgroup': {'index': 8, 'o3_class': 'C3', 'order': 3, 'schoenflies': 'C_3'},
                'transversal': [0, 3, 4, 6, 12, 13, 15, 20]
            },
            {
                'class_size': 1,
                'elements': [0, 9, 10, 11],
                'id': 'n04',
                'monomorphism': {
                    'count': 6,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 9, 10, 11],
                    'setting': [
                        {'g_class': 'C2', 'g_index': 9, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                        {'g_class': 'C2', 'g_index': 10, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': True,
                'normalizer_order': 24,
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
                        'irrep': 'E',
                        'terms': [{'irrep': 'A', 'multiplicity': 2}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'B1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'B2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'B3',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [
                            {'irrep': 'B1', 'multiplicity': 1},
                            {'irrep': 'B2', 'multiplicity': 1},
                            {'irrep': 'B3', 'multiplicity': 1}
                        ]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'B1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'B2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': 'B3',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [
                            {'irrep': 'B1', 'multiplicity': 1},
                            {'irrep': 'B2', 'multiplicity': 1},
                            {'irrep': 'B3', 'multiplicity': 1}
                        ]
                    }
                ],
                'subgroup': {'index': 6, 'o3_class': 'D2', 'order': 4, 'schoenflies': 'D_2'},
                'transversal': [0, 1, 2, 12, 14, 16]
            },
            {
                'class_size': 3,
                'elements': [0, 9, 12, 13],
                'id': 'n05',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 9, 12, 13],
                    'setting': [
                        {'g_class': 'C2', 'g_index': 9, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                        {'g_class': 'S4', 'g_index': 12, 'g_symbol': 'S_4', 'h_index': 2, 'h_symbol': 'S_4'}
                    ]
                },
                'normal': False,
                'normalizer_order': 8,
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
                        'irrep': 'E',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [
                            {'irrep': 'A', 'multiplicity': 1},
                            {'irrep': '1E1', 'multiplicity': 1},
                            {'irrep': '2E1', 'multiplicity': 1}
                        ]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'B',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '1E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': '2E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [
                            {'irrep': 'B', 'multiplicity': 1},
                            {'irrep': '1E1', 'multiplicity': 1},
                            {'irrep': '2E1', 'multiplicity': 1}
                        ]
                    }
                ],
                'subgroup': {'index': 6, 'o3_class': 'S4', 'order': 4, 'schoenflies': 'S_4'},
                'transversal': [0, 1, 2, 4, 5, 10]
            },
            {
                'class_size': 3,
                'elements': [0, 9, 21, 23],
                'id': 'n06',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 9, 21, 23],
                    'setting': [
                        {'g_class': 'C2', 'g_index': 9, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                        {
                            'g_class': 'sd',
                            'g_index': 21,
                            'g_symbol': 'sigma_d',
                            'h_index': 2,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': False,
                'normalizer_order': 8,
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
                        'dim': 2,
                        'irrep': 'E',
                        'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'A2', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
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
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'B2',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [
                            {'irrep': 'A2', 'multiplicity': 1},
                            {'irrep': 'B1', 'multiplicity': 1},
                            {'irrep': 'B2', 'multiplicity': 1}
                        ]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'unique'
                            },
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
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [
                            {'irrep': 'A1', 'multiplicity': 1},
                            {'irrep': 'B1', 'multiplicity': 1},
                            {'irrep': 'B2', 'multiplicity': 1}
                        ]
                    }
                ],
                'subgroup': {'index': 6, 'o3_class': 'C2v', 'order': 4, 'schoenflies': 'C_2v'},
                'transversal': [0, 1, 2, 4, 5, 10]
            },
            {
                'class_size': 4,
                'elements': [0, 1, 2, 20, 21, 22],
                'id': 'n07',
                'monomorphism': {
                    'count': 6,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 20, 21, 22],
                    'setting': [
                        {'g_class': 'C3', 'g_index': 1, 'g_symbol': 'C_3', 'h_index': 1, 'h_symbol': 'C_3'},
                        {
                            'g_class': 'sd',
                            'g_index': 20,
                            'g_symbol': 'sigma_d',
                            'h_index': 3,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': False,
                'normalizer_order': 6,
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
                                    {'mu': 2, 'terms': [{'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E',
                        'terms': [{'irrep': 'E1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(3,1),
                                'irrep': 'A2',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': Rational(1,1), 'i': 2},
                                            {'e': Rational(-1,1), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(3,1),
                                'irrep': 'E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3}
                                        ]
                                    },
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': Rational(-1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2},
                                            {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}, {'irrep': 'E1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(3,1),
                                'irrep': 'A1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': Rational(1,1), 'i': 2},
                                            {'e': Rational(-1,1), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(3,1),
                                'irrep': 'E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3}
                                        ]
                                    },
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 2},
                                            {'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'i': 3}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'E1', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 4, 'o3_class': 'C3v', 'order': 6, 'schoenflies': 'C_3v'},
                'transversal': [0, 3, 4, 6]
            },
            {
                'class_size': 3,
                'elements': [0, 9, 10, 11, 12, 13, 21, 23],
                'id': 'n08',
                'monomorphism': {
                    'count': 4,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 9, 10, 11, 12, 13, 23, 21],
                    'setting': [
                        {'g_class': 'C2', 'g_index': 9, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                        {'g_class': 'C2', 'g_index': 10, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'},
                        {'g_class': 'S4', 'g_index': 12, 'g_symbol': 'S_4', 'h_index': 4, 'h_symbol': 'S_4'}
                    ]
                },
                'normal': False,
                'normalizer_order': 8,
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
                                'irrep': 'B1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': 'A2',
                        'terms': [{'irrep': 'B1', 'multiplicity': 1}]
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
                                'irrep': 'B1',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E',
                        'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'B1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'A2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    },
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': Rational(-1,1), 'i': 1},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [{'irrep': 'A2', 'multiplicity': 1}, {'irrep': 'E1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'B2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'E1',
                                'kappa': 1,
                                'partners': [
                                    {
                                        'mu': 1,
                                        'terms': [
                                            {'e': Rational(1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    },
                                    {
                                        'mu': 2,
                                        'terms': [
                                            {'e': Rational(-1,1), 'i': 1},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                        ]
                                    }
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [{'irrep': 'B2', 'multiplicity': 1}, {'irrep': 'E1', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 3, 'o3_class': 'D2d', 'order': 8, 'schoenflies': 'D_2d'},
                'transversal': [0, 1, 2]
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                'id': 'n09',
                'monomorphism': {
                    'count': 24,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 3, 5, 7, 2, 4, 6, 8, 9, 10, 11],
                    'setting': [
                        {'g_class': 'C3', 'g_index': 1, 'g_symbol': 'C_3', 'h_index': 1, 'h_symbol': 'C_3'},
                        {'g_class': 'C3', 'g_index': 3, 'g_symbol': 'C_3', 'h_index': 2, 'h_symbol': 'C_3'}
                    ]
                },
                'normal': True,
                'normalizer_order': 24,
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
                                'irrep': '1E',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 2}]}],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(1,1),
                                'irrep': '2E',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E',
                        'terms': [{'irrep': '1E', 'multiplicity': 1}, {'irrep': '2E', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'T',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 3}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [{'irrep': 'T', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'T',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 3}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [{'irrep': 'T', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 2, 'o3_class': 'T', 'order': 12, 'schoenflies': 'T'},
                'transversal': [0, 12]
            },
            {
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                'id': 'n10',
                'monomorphism': {
                    'count': 24,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    'setting': [
                        {'g_class': 'C3', 'g_index': 1, 'g_symbol': 'C_3', 'h_index': 1, 'h_symbol': 'C_3'},
                        {'g_class': 'C3', 'g_index': 3, 'g_symbol': 'C_3', 'h_index': 3, 'h_symbol': 'C_3'},
                        {'g_class': 'S4', 'g_index': 12, 'g_symbol': 'S_4', 'h_index': 12, 'h_symbol': 'S_4'}
                    ]
                },
                'normal': True,
                'normalizer_order': 24,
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
                                'irrep': 'E',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 2,
                        'irrep': 'E',
                        'terms': [{'irrep': 'E', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'T1',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 3}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T1',
                        'terms': [{'irrep': 'T1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': 'T2',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]},
                                    {'mu': 2, 'terms': [{'e': Rational(1,1), 'i': 2}]},
                                    {'mu': 3, 'terms': [{'e': Rational(1,1), 'i': 3}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [{'irrep': 'T2', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 1, 'o3_class': 'Td', 'order': 24, 'schoenflies': 'T_d'},
                'transversal': [0]
            }
        ],
        'embeddings_with_alternative_settings': 0
    },
    'subduction_o3': {
        'J_max_tabulated': 20,
        'domain': 'integer J',
        'embedding': {'id': 'T_d/standard'},
        'parities': {
            'g': {
                'increment': {'A1': 1, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 3},
                'residues': [
                    {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                    {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
                    {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                    {'A1': 0, 'A2': 1, 'E': 0, 'T1': 1, 'T2': 1},
                    {'A1': 1, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 1},
                    {'A1': 0, 'A2': 0, 'E': 1, 'T1': 2, 'T2': 1},
                    {'A1': 1, 'A2': 1, 'E': 1, 'T1': 1, 'T2': 2},
                    {'A1': 0, 'A2': 1, 'E': 1, 'T1': 2, 'T2': 2},
                    {'A1': 1, 'A2': 0, 'E': 2, 'T1': 2, 'T2': 2},
                    {'A1': 1, 'A2': 1, 'E': 1, 'T1': 3, 'T2': 2},
                    {'A1': 1, 'A2': 1, 'E': 2, 'T1': 2, 'T2': 3},
                    {'A1': 0, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 3}
                ],
                'table': [
                    {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                    {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
                    {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                    {'A1': 0, 'A2': 1, 'E': 0, 'T1': 1, 'T2': 1},
                    {'A1': 1, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 1},
                    {'A1': 0, 'A2': 0, 'E': 1, 'T1': 2, 'T2': 1},
                    {'A1': 1, 'A2': 1, 'E': 1, 'T1': 1, 'T2': 2},
                    {'A1': 0, 'A2': 1, 'E': 1, 'T1': 2, 'T2': 2},
                    {'A1': 1, 'A2': 0, 'E': 2, 'T1': 2, 'T2': 2},
                    {'A1': 1, 'A2': 1, 'E': 1, 'T1': 3, 'T2': 2},
                    {'A1': 1, 'A2': 1, 'E': 2, 'T1': 2, 'T2': 3},
                    {'A1': 0, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 3},
                    {'A1': 2, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 3},
                    {'A1': 1, 'A2': 1, 'E': 2, 'T1': 4, 'T2': 3},
                    {'A1': 1, 'A2': 1, 'E': 3, 'T1': 3, 'T2': 4},
                    {'A1': 1, 'A2': 2, 'E': 2, 'T1': 4, 'T2': 4},
                    {'A1': 2, 'A2': 1, 'E': 3, 'T1': 4, 'T2': 4},
                    {'A1': 1, 'A2': 1, 'E': 3, 'T1': 5, 'T2': 4},
                    {'A1': 2, 'A2': 2, 'E': 3, 'T1': 4, 'T2': 5},
                    {'A1': 1, 'A2': 2, 'E': 3, 'T1': 5, 'T2': 5},
                    {'A1': 2, 'A2': 1, 'E': 4, 'T1': 5, 'T2': 5}
                ]
            },
            'u': {
                'increment': {'A1': 1, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 3},
                'residues': [
                    {'A1': 0, 'A2': 1, 'E': 0, 'T1': 0, 'T2': 0},
                    {'A1': 0, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 1},
                    {'A1': 0, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 0},
                    {'A1': 1, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 1},
                    {'A1': 0, 'A2': 1, 'E': 1, 'T1': 1, 'T2': 1},
                    {'A1': 0, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 2},
                    {'A1': 1, 'A2': 1, 'E': 1, 'T1': 2, 'T2': 1},
                    {'A1': 1, 'A2': 0, 'E': 1, 'T1': 2, 'T2': 2},
                    {'A1': 0, 'A2': 1, 'E': 2, 'T1': 2, 'T2': 2},
                    {'A1': 1, 'A2': 1, 'E': 1, 'T1': 2, 'T2': 3},
                    {'A1': 1, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 2},
                    {'A1': 1, 'A2': 0, 'E': 2, 'T1': 3, 'T2': 3}
                ],
                'table': [
                    {'A1': 0, 'A2': 1, 'E': 0, 'T1': 0, 'T2': 0},
                    {'A1': 0, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 1},
                    {'A1': 0, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 0},
                    {'A1': 1, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 1},
                    {'A1': 0, 'A2': 1, 'E': 1, 'T1': 1, 'T2': 1},
                    {'A1': 0, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 2},
                    {'A1': 1, 'A2': 1, 'E': 1, 'T1': 2, 'T2': 1},
                    {'A1': 1, 'A2': 0, 'E': 1, 'T1': 2, 'T2': 2},
                    {'A1': 0, 'A2': 1, 'E': 2, 'T1': 2, 'T2': 2},
                    {'A1': 1, 'A2': 1, 'E': 1, 'T1': 2, 'T2': 3},
                    {'A1': 1, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 2},
                    {'A1': 1, 'A2': 0, 'E': 2, 'T1': 3, 'T2': 3},
                    {'A1': 1, 'A2': 2, 'E': 2, 'T1': 3, 'T2': 3},
                    {'A1': 1, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 4},
                    {'A1': 1, 'A2': 1, 'E': 3, 'T1': 4, 'T2': 3},
                    {'A1': 2, 'A2': 1, 'E': 2, 'T1': 4, 'T2': 4},
                    {'A1': 1, 'A2': 2, 'E': 3, 'T1': 4, 'T2': 4},
                    {'A1': 1, 'A2': 1, 'E': 3, 'T1': 4, 'T2': 5},
                    {'A1': 2, 'A2': 2, 'E': 3, 'T1': 5, 'T2': 4},
                    {'A1': 2, 'A2': 1, 'E': 3, 'T1': 5, 'T2': 5},
                    {'A1': 1, 'A2': 2, 'E': 4, 'T1': 5, 'T2': 5}
                ]
            }
        },
        'period': 12
    },
    'subduction_unitary': {
        'levels': [
            {
                'bases_location': 'data/subduction_unitary/Td/E.json.gz',
                'chain': {
                    'image': 'C_3v',
                    'kind': 'U(2) > O(2) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = E_l of C_infv (l > 0), A_1 (l = 0), restricted to the image'
                },
                'dim': 2,
                'irrep': 'E',
                'irrep_id': 'E',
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
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {
                                        'components': [{'e': Rational(1,1), 'quanta': [3, 0]}, {'e': Rational(1,1), 'quanta': [0, 3]}],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'quanta': [3, 0]},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'quanta': [0, 3]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 5]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [5, 0]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [{'e': Rational(1,1), 'quanta': [4, 1]}, {'e': Rational(1,1), 'quanta': [1, 4]}],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'quanta': [4, 1]},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'quanta': [1, 4]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 1,
                                'v': 5,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [3, 2]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [2, 3]}], 'mu': 2}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [{'e': Rational(1,1), 'quanta': [6, 0]}, {'e': Rational(1,1), 'quanta': [0, 6]}],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'quanta': [6, 0]},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'quanta': [0, 6]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                        'denominator': [2, 3],
                        'numerators': [
                            {'coefficients': [1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                            {'coefficients': [0, 0, 0, 1], 'irrep': 'A_2', 'irrep_id': 'A2'},
                            {'coefficients': [0, 1, 1], 'irrep': 'E', 'irrep_id': 'E'},
                            {'coefficients': [0], 'irrep': 'T_1', 'irrep_id': 'T1'},
                            {'coefficients': [0], 'irrep': 'T_2', 'irrep_id': 'T2'}
                        ]
                    },
                    'harmonic': {
                        'l_max_tabulated': 12,
                        'table': [
                            {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                            {'A1': 1, 'A2': 1, 'E': 0, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                            {'A1': 1, 'A2': 1, 'E': 0, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                            {'A1': 1, 'A2': 1, 'E': 0, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                            {'A1': 1, 'A2': 1, 'E': 0, 'T1': 0, 'T2': 0}
                        ]
                    },
                    'increment': {'A1': 1, 'A2': 1, 'E': 2, 'T1': 0, 'T2': 0},
                    'period': 6,
                    'table': [
                        {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                        {'A1': 1, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
                        {'A1': 1, 'A2': 1, 'E': 1, 'T1': 0, 'T2': 0},
                        {'A1': 1, 'A2': 0, 'E': 2, 'T1': 0, 'T2': 0},
                        {'A1': 1, 'A2': 1, 'E': 2, 'T1': 0, 'T2': 0},
                        {'A1': 2, 'A2': 1, 'E': 2, 'T1': 0, 'T2': 0},
                        {'A1': 1, 'A2': 1, 'E': 3, 'T1': 0, 'T2': 0},
                        {'A1': 2, 'A2': 1, 'E': 3, 'T1': 0, 'T2': 0},
                        {'A1': 2, 'A2': 2, 'E': 3, 'T1': 0, 'T2': 0},
                        {'A1': 2, 'A2': 1, 'E': 4, 'T1': 0, 'T2': 0},
                        {'A1': 2, 'A2': 2, 'E': 4, 'T1': 0, 'T2': 0},
                        {'A1': 3, 'A2': 2, 'E': 4, 'T1': 0, 'T2': 0}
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
                        'table': {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                        'table': {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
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
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                        'table': {'A1': 1, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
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
                        'table': {'A1': 0, 'A2': 1, 'E': 0, 'T1': 0, 'T2': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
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
                        'table': {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 0},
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
                        'table': {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        'twoS': 0
                    }
                ]
            },
            {
                'bases_location': 'data/subduction_unitary/Td/T1.json.gz',
                'chain': {
                    'image': {
                        'conjugator': [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        'element_map': [0, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 2, 1, 4, 3, 6, 5, 18, 19, 20, 21, 22, 23],
                        'record': 'data/json/O.json'
                    },
                    'kind': 'U(3) > O(3) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = D^(l,(-1)^l) restricted to the image, pulled back by element_map'
                },
                'dim': 3,
                'irrep': 'T_1',
                'irrep_id': 'T1',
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
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [0, 0, 0]}], 'mu': 1}]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 1,
                                'v': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 0, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 1, 0]}], 'mu': 2},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 0, 1]}], 'mu': 3}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 2,
                                'v': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 0]
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [2, 0, 0]},
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 0]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 2]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 2,
                                'v': 2,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 1, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 0, 1]}], 'mu': 2},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 1, 0]}], 'mu': 3}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 0, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 2, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 2]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [1, 1, 1]}], 'mu': 1}]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [3, 0, 0]},
                                            {'e': Rational(-3,1), 'quanta': [1, 2, 0]},
                                            {'e': Rational(-3,1), 'quanta': [1, 0, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [2, 1, 0]},
                                            {'e': Rational(2,1), 'quanta': [0, 3, 0]},
                                            {'e': Rational(-3,1), 'quanta': [0, 1, 2]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [2, 0, 1]},
                                            {'e': Rational(-3,1), 'quanta': [0, 2, 1]},
                                            {'e': Rational(2,1), 'quanta': [0, 0, 3]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [1, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [2, 1, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 2]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 0, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 2, 1]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 1,
                                'v': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 0, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 2, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 1, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 3, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 2]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 0, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 2, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 3]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 0, 0]},
                                            {'e': Rational(-3,1), 'quanta': [2, 2, 0]},
                                            {'e': Rational(-3,1), 'quanta': [2, 0, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 0]},
                                            {'e': Rational(-3,1), 'quanta': [0, 2, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 0]
                                            },
                                            {'e': Rational(-6,1), 'quanta': [2, 2, 0]},
                                            {'e': (Rational(-6,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [2, 0, 2]},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 4, 0]},
                                            {
                                                'e': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 2]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [4, 0, 0]},
                                            {'e': Rational(-6,1), 'quanta': [2, 2, 0]},
                                            {
                                                'e': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 2]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 0]
                                            },
                                            {'e': (Rational(-6,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 2, 2]},
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [0, 3, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 3]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [3, 0, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 3]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 1, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 3, 0]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(6,1), 'quanta': [2, 1, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 3, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 3]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [3, 0, 1]},
                                            {'e': Rational(6,1), 'quanta': [1, 2, 1]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 3]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [3, 1, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 3, 0]},
                                            {'e': Rational(6,1), 'quanta': [1, 1, 2]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 2,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 0]
                                            },
                                            {'e': Rational(1,1), 'quanta': [2, 2, 0]},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [2, 0, 2]},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 4, 0]},
                                            {
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 2]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [4, 0, 0]},
                                            {'e': Rational(1,1), 'quanta': [2, 2, 0]},
                                            {
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 2]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 0]
                                            },
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 2, 2]},
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 2,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 1, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 3, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 3]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 0, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 2, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 3]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 1, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 3, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 1, 2]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 0, 0]},
                                            {'e': Rational(2,1), 'quanta': [2, 2, 0]},
                                            {'e': Rational(2,1), 'quanta': [2, 0, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 0]},
                                            {'e': Rational(2,1), 'quanta': [0, 2, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [3, 1, 1]
                                            },
                                            {
                                                'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [1, 3, 1]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [1, 1, 3]
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [3, 1, 1]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [1, 3, 1]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [1, 1, 3]
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 0, 0]},
                                            {'e': Rational(-5,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-5,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(15,1), 'quanta': [1, 2, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-5,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(15,1), 'quanta': [2, 1, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 5, 0]},
                                            {'e': Rational(-5,1), 'quanta': [0, 3, 2]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(15,1), 'quanta': [2, 2, 1]},
                                            {'e': Rational(-5,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(-5,1), 'quanta': [0, 2, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 5]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 2,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [5, 0, 0]},
                                            {'e': Rational(-10,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-10,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(9,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(-24,1), 'quanta': [1, 2, 2]},
                                            {'e': Rational(9,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(9,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(-10,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(-24,1), 'quanta': [2, 1, 2]},
                                            {'e': Rational(2,1), 'quanta': [0, 5, 0]},
                                            {'e': Rational(-10,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(9,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(9,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(-24,1), 'quanta': [2, 2, 1]},
                                            {'e': Rational(-10,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(9,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(-10,1), 'quanta': [0, 2, 3]},
                                            {'e': Rational(2,1), 'quanta': [0, 0, 5]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-2,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(-1,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(-2,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(2,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(-2,1), 'quanta': [0, 2, 3]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 1, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 3, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 1, 3]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [5, 0, 0]},
                                            {'e': Rational(-1,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(-3,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(-6,1), 'quanta': [1, 2, 2]},
                                            {'e': Rational(-3,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(-1,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(-6,1), 'quanta': [2, 1, 2]},
                                            {'e': Rational(2,1), 'quanta': [0, 5, 0]},
                                            {'e': Rational(-1,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(-3,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(-6,1), 'quanta': [2, 2, 1]},
                                            {'e': Rational(-1,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(-3,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 2, 3]},
                                            {'e': Rational(2,1), 'quanta': [0, 0, 5]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(-1,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(1,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(-1,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 2, 3]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 1,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 0, 0]},
                                            {'e': Rational(2,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(2,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(2,1), 'quanta': [1, 2, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(2,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(2,1), 'quanta': [2, 1, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 5, 0]},
                                            {'e': Rational(2,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 2, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(2,1), 'quanta': [0, 2, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 5]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [6, 0, 0]},
                                            {'e': Rational(-15,1), 'quanta': [4, 2, 0]},
                                            {'e': Rational(-15,1), 'quanta': [4, 0, 2]},
                                            {'e': Rational(-15,1), 'quanta': [2, 4, 0]},
                                            {'e': Rational(180,1), 'quanta': [2, 2, 2]},
                                            {'e': Rational(-15,1), 'quanta': [2, 0, 4]},
                                            {'e': Rational(2,1), 'quanta': [0, 6, 0]},
                                            {'e': Rational(-15,1), 'quanta': [0, 4, 2]},
                                            {'e': Rational(-15,1), 'quanta': [0, 2, 4]},
                                            {'e': Rational(2,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [4, 0, 2]},
                                            {'e': Rational(-1,1), 'quanta': [2, 4, 0]},
                                            {'e': Rational(1,1), 'quanta': [2, 0, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 2]},
                                            {'e': Rational(-1,1), 'quanta': [0, 2, 4]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [6, 0, 0]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(-10,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(-10,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(10,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(10,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 6, 0]},
                                            {
                                                'e': (Rational(-5,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [6, 0, 0]},
                                            {
                                                'e': (Rational(5,1) + Rational(10,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(-10,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 6, 0]
                                            },
                                            {
                                                'e': (Rational(-10,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(10,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(10,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(-10,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(-1,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(-10,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(10,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(10,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(-10,1), 'quanta': [1, 3, 2]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(3,1), 'quanta': [4, 1, 1]},
                                            {'e': Rational(-3,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(-3,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 3, 3]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(1,1), 'quanta': [3, 0, 3]},
                                            {'e': Rational(3,1), 'quanta': [1, 4, 1]},
                                            {'e': Rational(-3,1), 'quanta': [1, 2, 3]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 3, 0]},
                                            {'e': Rational(-3,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(-3,1), 'quanta': [1, 3, 2]},
                                            {'e': Rational(3,1), 'quanta': [1, 1, 4]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 2,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(10,1), 'quanta': [4, 1, 1]},
                                            {'e': Rational(-10,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(-10,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(13,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(-40,1), 'quanta': [0, 3, 3]},
                                            {'e': Rational(13,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(13,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(-10,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(-40,1), 'quanta': [3, 0, 3]},
                                            {'e': Rational(10,1), 'quanta': [1, 4, 1]},
                                            {'e': Rational(-10,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(13,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(13,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(-40,1), 'quanta': [3, 3, 0]},
                                            {'e': Rational(-10,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(13,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(-10,1), 'quanta': [1, 3, 2]},
                                            {'e': Rational(10,1), 'quanta': [1, 1, 4]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [6, 0, 0]},
                                            {'e': Rational(-2,1), 'quanta': [4, 2, 0]},
                                            {'e': Rational(-2,1), 'quanta': [4, 0, 2]},
                                            {'e': Rational(-2,1), 'quanta': [2, 4, 0]},
                                            {'e': Rational(-9,1), 'quanta': [2, 2, 2]},
                                            {'e': Rational(-2,1), 'quanta': [2, 0, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 6, 0]},
                                            {'e': Rational(-2,1), 'quanta': [0, 4, 2]},
                                            {'e': Rational(-2,1), 'quanta': [0, 2, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [6, 0, 0]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(-6,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 6, 0]},
                                            {
                                                'e': (Rational(6,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [6, 0, 0]},
                                            {
                                                'e': (Rational(-6,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(6,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 6, 0]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(-1,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(-1,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(1,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(-1,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 3, 2]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(6,1), 'quanta': [4, 1, 1]},
                                            {'e': Rational(5,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(5,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(-1,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(-2,1), 'quanta': [0, 3, 3]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(5,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(-2,1), 'quanta': [3, 0, 3]},
                                            {'e': Rational(6,1), 'quanta': [1, 4, 1]},
                                            {'e': Rational(5,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(-2,1), 'quanta': [3, 3, 0]},
                                            {'e': Rational(5,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(-1,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(5,1), 'quanta': [1, 3, 2]},
                                            {'e': Rational(6,1), 'quanta': [1, 1, 4]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 2,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [6, 0, 0]
                                            },
                                            {
                                                'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 6, 0]},
                                            {
                                                'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [6, 0, 0]},
                                            {
                                                'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 6, 0]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 2,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 1, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(2,1), 'quanta': [0, 3, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(2,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(2,1), 'quanta': [3, 0, 3]},
                                            {'e': Rational(1,1), 'quanta': [1, 4, 1]},
                                            {'e': Rational(2,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(2,1), 'quanta': [3, 3, 0]},
                                            {'e': Rational(2,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(2,1), 'quanta': [1, 3, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 1, 4]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [6, 0, 0]},
                                            {'e': Rational(3,1), 'quanta': [4, 2, 0]},
                                            {'e': Rational(3,1), 'quanta': [4, 0, 2]},
                                            {'e': Rational(3,1), 'quanta': [2, 4, 0]},
                                            {'e': Rational(6,1), 'quanta': [2, 2, 2]},
                                            {'e': Rational(3,1), 'quanta': [2, 0, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 6, 0]},
                                            {'e': Rational(3,1), 'quanta': [0, 4, 2]},
                                            {'e': Rational(3,1), 'quanta': [0, 2, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'v_max': 6
                    },
                    'generating_function': {
                        'denominator': [2, 4, 6],
                        'numerators': [
                            {'coefficients': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                            {'coefficients': [0, 0, 0, 1, 0, 0, 1], 'irrep': 'A_2', 'irrep_id': 'A2'},
                            {'coefficients': [0, 0, 1, 0, 1, 1, 0, 1], 'irrep': 'E', 'irrep_id': 'E'},
                            {'coefficients': [0, 1, 0, 1, 1, 1, 1, 0, 1], 'irrep': 'T_1', 'irrep_id': 'T1'},
                            {'coefficients': [0, 0, 1, 1, 1, 1, 1, 1], 'irrep': 'T_2', 'irrep_id': 'T2'}
                        ]
                    },
                    'harmonic': {
                        'l_max_tabulated': 12,
                        'table': [
                            {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                            {'A1': 0, 'A2': 1, 'E': 0, 'T1': 1, 'T2': 1},
                            {'A1': 1, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 1},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 2, 'T2': 1},
                            {'A1': 1, 'A2': 1, 'E': 1, 'T1': 1, 'T2': 2},
                            {'A1': 0, 'A2': 1, 'E': 1, 'T1': 2, 'T2': 2},
                            {'A1': 1, 'A2': 0, 'E': 2, 'T1': 2, 'T2': 2},
                            {'A1': 1, 'A2': 1, 'E': 1, 'T1': 3, 'T2': 2},
                            {'A1': 1, 'A2': 1, 'E': 2, 'T1': 2, 'T2': 3},
                            {'A1': 0, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 3},
                            {'A1': 2, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 3}
                        ]
                    },
                    'table': [
                        {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
                        {'A1': 1, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                        {'A1': 0, 'A2': 1, 'E': 0, 'T1': 2, 'T2': 1},
                        {'A1': 2, 'A2': 0, 'E': 2, 'T1': 1, 'T2': 2},
                        {'A1': 0, 'A2': 1, 'E': 1, 'T1': 4, 'T2': 2},
                        {'A1': 3, 'A2': 1, 'E': 3, 'T1': 2, 'T2': 4},
                        {'A1': 0, 'A2': 2, 'E': 2, 'T1': 6, 'T2': 4},
                        {'A1': 4, 'A2': 1, 'E': 5, 'T1': 4, 'T2': 6},
                        {'A1': 1, 'A2': 3, 'E': 3, 'T1': 9, 'T2': 6},
                        {'A1': 5, 'A2': 2, 'E': 7, 'T1': 6, 'T2': 9},
                        {'A1': 1, 'A2': 4, 'E': 5, 'T1': 12, 'T2': 9},
                        {'A1': 7, 'A2': 3, 'E': 9, 'T1': 9, 'T2': 12}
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
                        'table': {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1]], 'e': Rational(1,1)}], 'mu': 2},
                                    {'components': [{'determinant': [[3, 1]], 'e': Rational(1,1)}], 'mu': 3}
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 1,
                        'partition': [1],
                        'table': {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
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
                                            {'determinant': [[1, 1], [1, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'determinant': [[1, 1], [1, -1]],
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[2, 1], [2, -1]],
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {'determinant': [[3, 1], [3, -1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'determinant': [[1, 1], [1, -1]],
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[2, 1], [2, -1]],
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {'determinant': [[3, 1], [3, -1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[2, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 6,
                        'n': 2,
                        'partition': [2],
                        'table': {'A1': 1, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[2, 1], [3, 1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[1, 1], [3, 1]], 'e': Rational(-1,1)}], 'mu': 2},
                                    {'components': [{'determinant': [[1, 1], [2, 1]], 'e': Rational(1,1)}], 'mu': 3}
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 2,
                        'partition': [1, 1],
                        'table': {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [3, -1]], 'e': Rational(1,1)},
                                            {
                                                'determinant': [[1, 1], [2, -1], [3, 1]],
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[1, -1], [2, 1], [3, 1]],
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [3, -1]], 'e': Rational(1,1)},
                                            {
                                                'determinant': [[1, 1], [2, -1], [3, 1]],
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[1, -1], [2, 1], [3, 1]],
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [3, 1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [2, -1], [3, 1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, 1], [3, 1], [3, -1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1]], 'e': Rational(-1,1)},
                                            {'determinant': [[2, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [3, 1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [2, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 8,
                        'n': 3,
                        'partition': [2, 1],
                        'table': {'A1': 0, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 1},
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
                                        'components': [{'determinant': [[1, 1], [2, 1], [3, 1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 3,
                        'partition': [1, 1, 1],
                        'table': {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        'twoS': 3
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
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, 1], [1, -1], [3, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [2, -1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {
                                                'determinant': [[1, 1], [1, -1], [3, 1], [3, -1]],
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[2, 1], [2, -1], [3, 1], [3, -1]],
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {
                                                'determinant': [[1, 1], [1, -1], [3, 1], [3, -1]],
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[2, 1], [2, -1], [3, 1], [3, -1]],
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, 1], [1, -1], [2, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [2, -1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1], [2, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, -1], [3, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1], [3, 1], [3, -1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 6,
                        'n': 4,
                        'partition': [2, 2],
                        'table': {'A1': 1, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1], [3, 1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'determinant': [[1, 1], [2, 1], [2, -1], [3, 1]], 'e': Rational(-1,1)}],
                                        'mu': 2
                                    },
                                    {
                                        'components': [{'determinant': [[1, 1], [2, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 4,
                        'partition': [2, 1, 1],
                        'table': {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [2, -1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [2, -1], [3, 1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 5,
                        'partition': [2, 2, 1],
                        'table': {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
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
                                            {
                                                'determinant': [[1, 1], [1, -1], [2, 1], [2, -1], [3, 1], [3, -1]],
                                                'e': Rational(1,1)
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 6,
                        'partition': [2, 2, 2],
                        'table': {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        'twoS': 0
                    }
                ]
            },
            {
                'bases_location': 'data/subduction_unitary/Td/T2.json.gz',
                'chain': {
                    'image': {
                        'conjugator': [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        'element_map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                        'record': 'data/json/Td.json'
                    },
                    'kind': 'U(3) > O(3) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = D^(l,(-1)^l) restricted to the image, pulled back by element_map'
                },
                'dim': 3,
                'irrep': 'T_2',
                'irrep_id': 'T2',
                'partner_functions': ['x', 'y', 'z'],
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
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [0, 0, 0]}], 'mu': 1}]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 1,
                                'v': 1,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 0, 0]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 1, 0]}], 'mu': 2},
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 0, 1]}], 'mu': 3}
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 2,
                                'v': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 0]
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [2, 0, 0]},
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 0]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 2]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 2,
                                'v': 2,
                                'vectors': [
                                    {'components': [{'e': Rational(1,1), 'quanta': [0, 1, 1]}], 'mu': 1},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 0, 1]}], 'mu': 2},
                                    {'components': [{'e': Rational(1,1), 'quanta': [1, 1, 0]}], 'mu': 3}
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 2,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 0, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 2, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 2]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [{'components': [{'e': Rational(1,1), 'quanta': [1, 1, 1]}], 'mu': 1}]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [1, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [2, 1, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 2]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 0, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 2, 1]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 3,
                                'v': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [3, 0, 0]},
                                            {'e': Rational(-3,1), 'quanta': [1, 2, 0]},
                                            {'e': Rational(-3,1), 'quanta': [1, 0, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [2, 1, 0]},
                                            {'e': Rational(2,1), 'quanta': [0, 3, 0]},
                                            {'e': Rational(-3,1), 'quanta': [0, 1, 2]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [2, 0, 1]},
                                            {'e': Rational(-3,1), 'quanta': [0, 2, 1]},
                                            {'e': Rational(2,1), 'quanta': [0, 0, 3]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 1,
                                'v': 3,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 0, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 2, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 1, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 3, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 2]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 0, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 2, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 3]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 0, 0]},
                                            {'e': Rational(-3,1), 'quanta': [2, 2, 0]},
                                            {'e': Rational(-3,1), 'quanta': [2, 0, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 0]},
                                            {'e': Rational(-3,1), 'quanta': [0, 2, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 0]
                                            },
                                            {'e': Rational(-6,1), 'quanta': [2, 2, 0]},
                                            {'e': (Rational(-6,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [2, 0, 2]},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 4, 0]},
                                            {
                                                'e': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 2]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [4, 0, 0]},
                                            {'e': Rational(-6,1), 'quanta': [2, 2, 0]},
                                            {
                                                'e': (Rational(6,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 2]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 0]
                                            },
                                            {'e': (Rational(-6,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 2, 2]},
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [0, 3, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 3]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [3, 0, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 3]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 1, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 3, 0]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 4,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(6,1), 'quanta': [2, 1, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 3, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 3]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [3, 0, 1]},
                                            {'e': Rational(6,1), 'quanta': [1, 2, 1]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 3]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [3, 1, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 3, 0]},
                                            {'e': Rational(6,1), 'quanta': [1, 1, 2]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 2,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 0]
                                            },
                                            {'e': Rational(1,1), 'quanta': [2, 2, 0]},
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [2, 0, 2]},
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 4, 0]},
                                            {
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 2]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [4, 0, 0]},
                                            {'e': Rational(1,1), 'quanta': [2, 2, 0]},
                                            {
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 2]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 0]
                                            },
                                            {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 2, 2]},
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 2,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 1, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 3, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 3]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 0, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 2, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 3]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 1, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 3, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 1, 2]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 4,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 0, 0]},
                                            {'e': Rational(2,1), 'quanta': [2, 2, 0]},
                                            {'e': Rational(2,1), 'quanta': [2, 0, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 0]},
                                            {'e': Rational(2,1), 'quanta': [0, 2, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 4]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [3, 1, 1]
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [1, 3, 1]},
                                            {'e': Rational(-1,1), 'quanta': [1, 1, 3]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [3, 1, 1]},
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [1, 3, 1]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [1, 1, 3]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-2,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(-1,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(-2,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(2,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(-2,1), 'quanta': [0, 2, 3]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 0, 0]},
                                            {'e': Rational(-5,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-5,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(15,1), 'quanta': [1, 2, 2]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-5,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(15,1), 'quanta': [2, 1, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 5, 0]},
                                            {'e': Rational(-5,1), 'quanta': [0, 3, 2]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(15,1), 'quanta': [2, 2, 1]},
                                            {'e': Rational(-5,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(-5,1), 'quanta': [0, 2, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 5]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 2,
                                'l': 5,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [5, 0, 0]},
                                            {'e': Rational(-10,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-10,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(9,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(-24,1), 'quanta': [1, 2, 2]},
                                            {'e': Rational(9,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(9,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(-10,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(-24,1), 'quanta': [2, 1, 2]},
                                            {'e': Rational(2,1), 'quanta': [0, 5, 0]},
                                            {'e': Rational(-10,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(9,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(9,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(-24,1), 'quanta': [2, 2, 1]},
                                            {'e': Rational(-10,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(9,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(-10,1), 'quanta': [0, 2, 3]},
                                            {'e': Rational(2,1), 'quanta': [0, 0, 5]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 1, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 3, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 1, 3]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(-1,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(1,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(1,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(-1,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 2, 3]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 3,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [5, 0, 0]},
                                            {'e': Rational(-1,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(-3,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(-6,1), 'quanta': [1, 2, 2]},
                                            {'e': Rational(-3,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(-1,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(-6,1), 'quanta': [2, 1, 2]},
                                            {'e': Rational(2,1), 'quanta': [0, 5, 0]},
                                            {'e': Rational(-1,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(-3,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(-6,1), 'quanta': [2, 2, 1]},
                                            {'e': Rational(-1,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(-3,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 2, 3]},
                                            {'e': Rational(2,1), 'quanta': [0, 0, 5]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 1,
                                'v': 5,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 0, 0]},
                                            {'e': Rational(2,1), 'quanta': [3, 2, 0]},
                                            {'e': Rational(2,1), 'quanta': [3, 0, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 4, 0]},
                                            {'e': Rational(2,1), 'quanta': [1, 2, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 4]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 1, 0]},
                                            {'e': Rational(2,1), 'quanta': [2, 3, 0]},
                                            {'e': Rational(2,1), 'quanta': [2, 1, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 5, 0]},
                                            {'e': Rational(2,1), 'quanta': [0, 3, 2]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 4]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 0, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 2, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 0, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 1]},
                                            {'e': Rational(2,1), 'quanta': [0, 2, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 5]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(2,1), 'quanta': [6, 0, 0]},
                                            {'e': Rational(-15,1), 'quanta': [4, 2, 0]},
                                            {'e': Rational(-15,1), 'quanta': [4, 0, 2]},
                                            {'e': Rational(-15,1), 'quanta': [2, 4, 0]},
                                            {'e': Rational(180,1), 'quanta': [2, 2, 2]},
                                            {'e': Rational(-15,1), 'quanta': [2, 0, 4]},
                                            {'e': Rational(2,1), 'quanta': [0, 6, 0]},
                                            {'e': Rational(-15,1), 'quanta': [0, 4, 2]},
                                            {'e': Rational(-15,1), 'quanta': [0, 2, 4]},
                                            {'e': Rational(2,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_2',
                                'irrep_id': 'A2',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 2, 0]},
                                            {'e': Rational(-1,1), 'quanta': [4, 0, 2]},
                                            {'e': Rational(-1,1), 'quanta': [2, 4, 0]},
                                            {'e': Rational(1,1), 'quanta': [2, 0, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 4, 2]},
                                            {'e': Rational(-1,1), 'quanta': [0, 2, 4]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [6, 0, 0]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(-10,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(-10,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(10,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(10,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 6, 0]},
                                            {
                                                'e': (Rational(-5,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [6, 0, 0]},
                                            {
                                                'e': (Rational(5,1) + Rational(10,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(-10,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 6, 0]
                                            },
                                            {
                                                'e': (Rational(-10,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(10,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(10,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(-10,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(-1,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(-10,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(10,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(10,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(-10,1), 'quanta': [1, 3, 2]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(3,1), 'quanta': [4, 1, 1]},
                                            {'e': Rational(-3,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(-3,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 3, 3]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-3,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(1,1), 'quanta': [3, 0, 3]},
                                            {'e': Rational(3,1), 'quanta': [1, 4, 1]},
                                            {'e': Rational(-3,1), 'quanta': [1, 2, 3]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [3, 3, 0]},
                                            {'e': Rational(-3,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(-3,1), 'quanta': [1, 3, 2]},
                                            {'e': Rational(3,1), 'quanta': [1, 1, 4]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 2,
                                'l': 6,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(10,1), 'quanta': [4, 1, 1]},
                                            {'e': Rational(-10,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(-10,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(13,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(-40,1), 'quanta': [0, 3, 3]},
                                            {'e': Rational(13,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(13,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(-10,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(-40,1), 'quanta': [3, 0, 3]},
                                            {'e': Rational(10,1), 'quanta': [1, 4, 1]},
                                            {'e': Rational(-10,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(13,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(13,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(-40,1), 'quanta': [3, 3, 0]},
                                            {'e': Rational(-10,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(13,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(-10,1), 'quanta': [1, 3, 2]},
                                            {'e': Rational(10,1), 'quanta': [1, 1, 4]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [6, 0, 0]},
                                            {'e': Rational(-2,1), 'quanta': [4, 2, 0]},
                                            {'e': Rational(-2,1), 'quanta': [4, 0, 2]},
                                            {'e': Rational(-2,1), 'quanta': [2, 4, 0]},
                                            {'e': Rational(-9,1), 'quanta': [2, 2, 2]},
                                            {'e': Rational(-2,1), 'quanta': [2, 0, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 6, 0]},
                                            {'e': Rational(-2,1), 'quanta': [0, 4, 2]},
                                            {'e': Rational(-2,1), 'quanta': [0, 2, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [6, 0, 0]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(-6,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 6, 0]},
                                            {
                                                'e': (Rational(6,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [6, 0, 0]},
                                            {
                                                'e': (Rational(-6,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(6,1) + Rational(5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(-5,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(5,1) + Rational(6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 6, 0]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(-5,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(-6,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(-1,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(-1,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(1,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(1,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(-1,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(-1,1), 'quanta': [1, 3, 2]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 4,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(6,1), 'quanta': [4, 1, 1]},
                                            {'e': Rational(5,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(5,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(-1,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(-2,1), 'quanta': [0, 3, 3]},
                                            {'e': Rational(-1,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(5,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(-2,1), 'quanta': [3, 0, 3]},
                                            {'e': Rational(6,1), 'quanta': [1, 4, 1]},
                                            {'e': Rational(5,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(-1,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(-1,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(-2,1), 'quanta': [3, 3, 0]},
                                            {'e': Rational(5,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(-1,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(5,1), 'quanta': [1, 3, 2]},
                                            {'e': Rational(6,1), 'quanta': [1, 1, 4]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'l': 2,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [6, 0, 0]
                                            },
                                            {
                                                'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [0, 6, 0]},
                                            {
                                                'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3))), 'quanta': [6, 0, 0]},
                                            {
                                                'e': (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 2, 0]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [4, 0, 2]
                                            },
                                            {
                                                'e': (Rational(2,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 4, 0]
                                            },
                                            {
                                                'e': (Rational(-2,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [2, 0, 4]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 6, 0]
                                            },
                                            {
                                                'e': (Rational(1,1) + Rational(2,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 4, 2]
                                            },
                                            {
                                                'e': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3))),
                                                'quanta': [0, 2, 4]
                                            },
                                            {'e': Rational(-1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'l': 2,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [4, 1, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 3, 1]},
                                            {'e': Rational(2,1), 'quanta': [2, 1, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 5, 1]},
                                            {'e': Rational(2,1), 'quanta': [0, 3, 3]},
                                            {'e': Rational(1,1), 'quanta': [0, 1, 5]}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 0, 1]},
                                            {'e': Rational(2,1), 'quanta': [3, 2, 1]},
                                            {'e': Rational(2,1), 'quanta': [3, 0, 3]},
                                            {'e': Rational(1,1), 'quanta': [1, 4, 1]},
                                            {'e': Rational(2,1), 'quanta': [1, 2, 3]},
                                            {'e': Rational(1,1), 'quanta': [1, 0, 5]}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [5, 1, 0]},
                                            {'e': Rational(2,1), 'quanta': [3, 3, 0]},
                                            {'e': Rational(2,1), 'quanta': [3, 1, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 5, 0]},
                                            {'e': Rational(2,1), 'quanta': [1, 3, 2]},
                                            {'e': Rational(1,1), 'quanta': [1, 1, 4]}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'irrep': 'A_1',
                                'irrep_id': 'A1',
                                'kappa': 1,
                                'l': 0,
                                'v': 6,
                                'vectors': [
                                    {
                                        'components': [
                                            {'e': Rational(1,1), 'quanta': [6, 0, 0]},
                                            {'e': Rational(3,1), 'quanta': [4, 2, 0]},
                                            {'e': Rational(3,1), 'quanta': [4, 0, 2]},
                                            {'e': Rational(3,1), 'quanta': [2, 4, 0]},
                                            {'e': Rational(6,1), 'quanta': [2, 2, 2]},
                                            {'e': Rational(3,1), 'quanta': [2, 0, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 6, 0]},
                                            {'e': Rational(3,1), 'quanta': [0, 4, 2]},
                                            {'e': Rational(3,1), 'quanta': [0, 2, 4]},
                                            {'e': Rational(1,1), 'quanta': [0, 0, 6]}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'v_max': 6
                    },
                    'generating_function': {
                        'denominator': [2, 3, 4],
                        'numerators': [
                            {'coefficients': [1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                            {'coefficients': [0, 0, 0, 0, 0, 0, 1], 'irrep': 'A_2', 'irrep_id': 'A2'},
                            {'coefficients': [0, 0, 1, 0, 1], 'irrep': 'E', 'irrep_id': 'E'},
                            {'coefficients': [0, 0, 0, 1, 1, 1], 'irrep': 'T_1', 'irrep_id': 'T1'},
                            {'coefficients': [0, 1, 1, 1], 'irrep': 'T_2', 'irrep_id': 'T2'}
                        ]
                    },
                    'harmonic': {
                        'l_max_tabulated': 12,
                        'table': [
                            {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                            {'A1': 0, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 1},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                            {'A1': 1, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 1},
                            {'A1': 1, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 1},
                            {'A1': 0, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 2},
                            {'A1': 1, 'A2': 1, 'E': 1, 'T1': 1, 'T2': 2},
                            {'A1': 1, 'A2': 0, 'E': 1, 'T1': 2, 'T2': 2},
                            {'A1': 1, 'A2': 0, 'E': 2, 'T1': 2, 'T2': 2},
                            {'A1': 1, 'A2': 1, 'E': 1, 'T1': 2, 'T2': 3},
                            {'A1': 1, 'A2': 1, 'E': 2, 'T1': 2, 'T2': 3},
                            {'A1': 1, 'A2': 0, 'E': 2, 'T1': 3, 'T2': 3},
                            {'A1': 2, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 3}
                        ]
                    },
                    'table': [
                        {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        {'A1': 0, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 1},
                        {'A1': 1, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                        {'A1': 1, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 2},
                        {'A1': 2, 'A2': 0, 'E': 2, 'T1': 1, 'T2': 2},
                        {'A1': 1, 'A2': 0, 'E': 1, 'T1': 2, 'T2': 4},
                        {'A1': 3, 'A2': 1, 'E': 3, 'T1': 2, 'T2': 4},
                        {'A1': 2, 'A2': 0, 'E': 2, 'T1': 4, 'T2': 6},
                        {'A1': 4, 'A2': 1, 'E': 5, 'T1': 4, 'T2': 6},
                        {'A1': 3, 'A2': 1, 'E': 3, 'T1': 6, 'T2': 9},
                        {'A1': 5, 'A2': 2, 'E': 7, 'T1': 6, 'T2': 9},
                        {'A1': 4, 'A2': 1, 'E': 5, 'T1': 9, 'T2': 12},
                        {'A1': 7, 'A2': 3, 'E': 9, 'T1': 9, 'T2': 12}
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
                        'table': {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[1, 1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[2, 1]], 'e': Rational(1,1)}], 'mu': 2},
                                    {'components': [{'determinant': [[3, 1]], 'e': Rational(1,1)}], 'mu': 3}
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 1,
                        'partition': [1],
                        'table': {'A1': 0, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 1},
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
                                            {'determinant': [[1, 1], [1, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'determinant': [[1, 1], [1, -1]],
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[2, 1], [2, -1]],
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {'determinant': [[3, 1], [3, -1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'determinant': [[1, 1], [1, -1]],
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[2, 1], [2, -1]],
                                                'e': (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {'determinant': [[3, 1], [3, -1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[2, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 6,
                        'n': 2,
                        'partition': [2],
                        'table': {'A1': 1, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'vectors': [
                                    {'components': [{'determinant': [[2, 1], [3, 1]], 'e': Rational(1,1)}], 'mu': 1},
                                    {'components': [{'determinant': [[1, 1], [3, 1]], 'e': Rational(-1,1)}], 'mu': 2},
                                    {'components': [{'determinant': [[1, 1], [2, 1]], 'e': Rational(1,1)}], 'mu': 3}
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 2,
                        'partition': [1, 1],
                        'table': {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {
                                                'determinant': [[1, 1], [2, 1], [3, -1]],
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                                            },
                                            {
                                                'determinant': [[1, 1], [2, -1], [3, 1]],
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)))
                                            },
                                            {
                                                'determinant': [[1, -1], [2, 1], [3, 1]],
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)) + Rational(-1,1)*exp(2*pi*I*Rational(3,12)))
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {
                                                'determinant': [[1, 1], [2, 1], [3, -1]],
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                                            },
                                            {
                                                'determinant': [[1, 1], [2, -1], [3, 1]],
                                                'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,12)) + Rational(1,1)*exp(2*pi*I*Rational(3,12)))
                                            },
                                            {
                                                'determinant': [[1, -1], [2, 1], [3, 1]],
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,12)))
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, 1], [3, 1], [3, -1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1]], 'e': Rational(-1,1)},
                                            {'determinant': [[2, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [3, 1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [2, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [3, 1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [2, -1], [3, 1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 8,
                        'n': 3,
                        'partition': [2, 1],
                        'table': {'A1': 0, 'A2': 0, 'E': 1, 'T1': 1, 'T2': 1},
                        'twoS': 1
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
                                        'components': [{'determinant': [[1, 1], [2, 1], [3, 1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 3,
                        'partition': [1, 1, 1],
                        'table': {'A1': 0, 'A2': 1, 'E': 0, 'T1': 0, 'T2': 0},
                        'twoS': 3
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
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, 1], [1, -1], [3, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[2, 1], [2, -1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 1
                                    }
                                ]
                            },
                            {
                                'dim': 2,
                                'irrep': 'E',
                                'irrep_id': 'E',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {
                                                'determinant': [[1, 1], [1, -1], [3, 1], [3, -1]],
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[2, 1], [2, -1], [3, 1], [3, -1]],
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            }
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [2, -1]], 'e': Rational(1,1)},
                                            {
                                                'determinant': [[1, 1], [1, -1], [3, 1], [3, -1]],
                                                'e': (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,3)))
                                            },
                                            {
                                                'determinant': [[2, 1], [2, -1], [3, 1], [3, -1]],
                                                'e': (Rational(1,1)*exp(2*pi*I*Rational(1,3)))
                                            }
                                        ],
                                        'mu': 2
                                    }
                                ]
                            },
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, 1], [1, -1], [2, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [2, -1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1], [2, -1], [3, 1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, -1], [3, 1], [3, -1]], 'e': Rational(1,1)},
                                            {'determinant': [[1, -1], [2, 1], [3, 1], [3, -1]], 'e': Rational(-1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 6,
                        'n': 4,
                        'partition': [2, 2],
                        'table': {'A1': 1, 'A2': 0, 'E': 1, 'T1': 0, 'T2': 1},
                        'twoS': 0
                    },
                    {
                        'bases': [
                            {
                                'dim': 3,
                                'irrep': 'T_1',
                                'irrep_id': 'T1',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [{'determinant': [[1, 1], [1, -1], [2, 1], [3, 1]], 'e': Rational(1,1)}],
                                        'mu': 1
                                    },
                                    {
                                        'components': [{'determinant': [[1, 1], [2, 1], [2, -1], [3, 1]], 'e': Rational(-1,1)}],
                                        'mu': 2
                                    },
                                    {
                                        'components': [{'determinant': [[1, 1], [2, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 4,
                        'partition': [2, 1, 1],
                        'table': {'A1': 0, 'A2': 0, 'E': 0, 'T1': 1, 'T2': 0},
                        'twoS': 2
                    },
                    {
                        'bases': [
                            {
                                'dim': 3,
                                'irrep': 'T_2',
                                'irrep_id': 'T2',
                                'kappa': 1,
                                'vectors': [
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [2, 1], [2, -1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 1
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [3, 1], [3, -1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 2
                                    },
                                    {
                                        'components': [
                                            {'determinant': [[1, 1], [1, -1], [2, 1], [2, -1], [3, 1]], 'e': Rational(1,1)}
                                        ],
                                        'mu': 3
                                    }
                                ]
                            }
                        ],
                        'dim': 3,
                        'n': 5,
                        'partition': [2, 2, 1],
                        'table': {'A1': 0, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 1},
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
                                            {
                                                'determinant': [[1, 1], [1, -1], [2, 1], [2, -1], [3, 1], [3, -1]],
                                                'e': Rational(1,1)
                                            }
                                        ],
                                        'mu': 1
                                    }
                                ]
                            }
                        ],
                        'dim': 1,
                        'n': 6,
                        'partition': [2, 2, 2],
                        'table': {'A1': 1, 'A2': 0, 'E': 0, 'T1': 0, 'T2': 0},
                        'twoS': 0
                    }
                ]
            }
        ]
    },
    'subgroup_lattice': {
        'counts': {
            'g_classes': 11,
            'g_classes_by_order': {'1': 1, '12': 1, '2': 2, '24': 1, '3': 1, '4': 3, '6': 1, '8': 1},
            'o3_classes': 11,
            'o3_classes_by_order': {'1': 1, '12': 1, '2': 2, '24': 1, '3': 1, '4': 3, '6': 1, '8': 1},
            'subgroups': 30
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
                    'upper_elements': [0, 9]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n00',
                'upper': 'n02',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 18]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n00',
                'upper': 'n03',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 1, 2]
                }
            },
            {
                'embeddings_in_upper': 3,
                'index': 2,
                'lower': 'n01',
                'upper': 'n04',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 9],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 9, 10, 11]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n01',
                'upper': 'n05',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 9],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 9, 12, 13]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n01',
                'upper': 'n06',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 9],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 9, 21, 23]
                }
            },
            {
                'embeddings_in_upper': 2,
                'index': 2,
                'lower': 'n02',
                'upper': 'n06',
                'witness': {
                    'conjugator': 5,
                    'conjugator_symbol': 'C_3',
                    'lower_elements': [0, 21],
                    'lower_poles': [
                        {'kind': 'none'},
                        {
                            'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'sigma_d'],
                    'upper_elements': [0, 9, 21, 23]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n02',
                'upper': 'n07',
                'witness': {
                    'conjugator': 4,
                    'conjugator_symbol': 'C_3^2',
                    'lower_elements': [0, 20],
                    'lower_poles': [
                        {'kind': 'none'},
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'sigma_d'],
                    'upper_elements': [0, 1, 2, 20, 21, 22]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n03',
                'upper': 'n07',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_3', 'C_3^2'],
                    'upper_elements': [0, 1, 2, 20, 21, 22]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 4,
                'lower': 'n03',
                'upper': 'n09',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_3', 'C_3^2'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n04',
                'upper': 'n08',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 9, 10, 11],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2', 'C_2', 'C_2'],
                    'upper_elements': [0, 9, 10, 11, 12, 13, 21, 23]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n04',
                'upper': 'n09',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 9, 10, 11],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2', 'C_2', 'C_2'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n05',
                'upper': 'n08',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 9, 12, 13],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2', 'S_4', 'S_4^3'],
                    'upper_elements': [0, 9, 10, 11, 12, 13, 21, 23]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n06',
                'upper': 'n08',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 9, 21, 23],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {
                            'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'C_2', 'sigma_d', 'sigma_d'],
                    'upper_elements': [0, 9, 10, 11, 12, 13, 21, 23]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 4,
                'lower': 'n07',
                'upper': 'n10',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 20, 21, 22],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {
                            'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'C_3', 'C_3^2', 'sigma_d', 'sigma_d', 'sigma_d'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n08',
                'upper': 'n10',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 9, 10, 11, 12, 13, 21, 23],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {
                            'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        },
                        {
                            'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'C_2', 'C_2', 'C_2', 'S_4', 'S_4^3', 'sigma_d', 'sigma_d'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n09',
                'upper': 'n10',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(-1,1), Rational(1,1), Rational(-1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(-1,1), Rational(1,1), Rational(-1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(-1,1), Rational(-1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(-1,1), Rational(-1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_3', 'C_3^2', 'C_3', 'C_3^2', 'C_3', 'C_3^2', 'C_3', 'C_3^2', 'C_2', 'C_2', 'C_2'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
                }
            }
        ],
        'nodes': [
            {
                'centralizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    'node': 'n10'
                },
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0]}],
                    'representative': {'class_ids': ['E'], 'elements': [0], 'poles': [{'kind': 'none'}], 'symbols': ['E']}
                },
                'id': 'n00',
                'index': 24,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    'node': 'n10'
                },
                'normalizer_order': 24,
                'o3_class': 'C1',
                'o3_schoenflies': 'C_1',
                'order': 1
            },
            {
                'centralizer': {'elements': [0, 9, 10, 11, 12, 13, 21, 23], 'node': 'n08'},
                'class_size': 3,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 9]},
                        {'conjugator': 2, 'conjugator_symbol': 'C_3^2', 'elements': [0, 10]},
                        {'conjugator': 1, 'conjugator_symbol': 'C_3', 'elements': [0, 11]}
                    ],
                    'representative': {
                        'class_ids': ['C2', 'E'],
                        'elements': [0, 9],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_2']
                    }
                },
                'id': 'n01',
                'index': 12,
                'normal': False,
                'normalizer': {'elements': [0, 9, 10, 11, 12, 13, 21, 23], 'node': 'n08'},
                'normalizer_order': 8,
                'o3_class': 'C2',
                'o3_schoenflies': 'C_2',
                'order': 2
            },
            {
                'centralizer': {'elements': [0, 10, 18, 22], 'node': 'n06'},
                'class_size': 6,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 18]},
                        {'conjugator': 2, 'conjugator_symbol': 'C_3^2', 'elements': [0, 19]},
                        {'conjugator': 4, 'conjugator_symbol': 'C_3^2', 'elements': [0, 20]},
                        {'conjugator': 5, 'conjugator_symbol': 'C_3', 'elements': [0, 21]},
                        {'conjugator': 9, 'conjugator_symbol': 'C_2', 'elements': [0, 22]},
                        {'conjugator': 1, 'conjugator_symbol': 'C_3', 'elements': [0, 23]}
                    ],
                    'representative': {
                        'class_ids': ['E', 'sd'],
                        'elements': [0, 18],
                        'poles': [
                            {'kind': 'none'},
                            {
                                'cartesian': [Rational(-1,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'sigma_d']
                    }
                },
                'id': 'n02',
                'index': 12,
                'normal': False,
                'normalizer': {'elements': [0, 10, 18, 22], 'node': 'n06'},
                'normalizer_order': 4,
                'o3_class': 'C1v',
                'o3_schoenflies': 'C_s',
                'order': 2
            },
            {
                'centralizer': {'elements': [0, 1, 2], 'node': 'n03'},
                'class_size': 4,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 2]},
                        {'conjugator': 5, 'conjugator_symbol': 'C_3', 'elements': [0, 3, 4]},
                        {'conjugator': 4, 'conjugator_symbol': 'C_3^2', 'elements': [0, 5, 6]},
                        {'conjugator': 3, 'conjugator_symbol': 'C_3', 'elements': [0, 7, 8]}
                    ],
                    'representative': {
                        'class_ids': ['C3', 'E'],
                        'elements': [0, 1, 2],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_3', 'C_3^2']
                    }
                },
                'id': 'n03',
                'index': 8,
                'normal': False,
                'normalizer': {'elements': [0, 1, 2, 20, 21, 22], 'node': 'n07'},
                'normalizer_order': 6,
                'o3_class': 'C3',
                'o3_schoenflies': 'C_3',
                'order': 3
            },
            {
                'centralizer': {'elements': [0, 9, 10, 11], 'node': 'n04'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 9, 10, 11]}],
                    'representative': {
                        'class_ids': ['C2', 'E'],
                        'elements': [0, 9, 10, 11],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_2', 'C_2', 'C_2']
                    }
                },
                'id': 'n04',
                'index': 6,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    'node': 'n10'
                },
                'normalizer_order': 24,
                'o3_class': 'D2',
                'o3_schoenflies': 'D_2',
                'order': 4
            },
            {
                'centralizer': {'elements': [0, 9, 12, 13], 'node': 'n05'},
                'class_size': 3,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 9, 12, 13]},
                        {'conjugator': 2, 'conjugator_symbol': 'C_3^2', 'elements': [0, 10, 14, 15]},
                        {'conjugator': 1, 'conjugator_symbol': 'C_3', 'elements': [0, 11, 16, 17]}
                    ],
                    'representative': {
                        'class_ids': ['C2', 'E', 'S4'],
                        'elements': [0, 9, 12, 13],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_2', 'S_4', 'S_4^3']
                    }
                },
                'id': 'n05',
                'index': 6,
                'normal': False,
                'normalizer': {'elements': [0, 9, 10, 11, 12, 13, 21, 23], 'node': 'n08'},
                'normalizer_order': 8,
                'o3_class': 'S4',
                'o3_schoenflies': 'S_4',
                'order': 4
            },
            {
                'centralizer': {'elements': [0, 9, 21, 23], 'node': 'n06'},
                'class_size': 3,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 9, 21, 23]},
                        {'conjugator': 2, 'conjugator_symbol': 'C_3^2', 'elements': [0, 10, 18, 22]},
                        {'conjugator': 1, 'conjugator_symbol': 'C_3', 'elements': [0, 11, 19, 20]}
                    ],
                    'representative': {
                        'class_ids': ['C2', 'E', 'sd'],
                        'elements': [0, 9, 21, 23],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {
                                'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'C_2', 'sigma_d', 'sigma_d']
                    }
                },
                'id': 'n06',
                'index': 6,
                'normal': False,
                'normalizer': {'elements': [0, 9, 10, 11, 12, 13, 21, 23], 'node': 'n08'},
                'normalizer_order': 8,
                'o3_class': 'C2v',
                'o3_schoenflies': 'C_2v',
                'order': 4
            },
            {
                'centralizer': {'elements': [0], 'node': 'n00'},
                'class_size': 4,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 2, 20, 21, 22]},
                        {'conjugator': 5, 'conjugator_symbol': 'C_3', 'elements': [0, 3, 4, 18, 20, 23]},
                        {'conjugator': 4, 'conjugator_symbol': 'C_3^2', 'elements': [0, 5, 6, 19, 22, 23]},
                        {'conjugator': 3, 'conjugator_symbol': 'C_3', 'elements': [0, 7, 8, 18, 19, 21]}
                    ],
                    'representative': {
                        'class_ids': ['C3', 'E', 'sd'],
                        'elements': [0, 1, 2, 20, 21, 22],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'C_3', 'C_3^2', 'sigma_d', 'sigma_d', 'sigma_d']
                    }
                },
                'id': 'n07',
                'index': 4,
                'normal': False,
                'normalizer': {'elements': [0, 1, 2, 20, 21, 22], 'node': 'n07'},
                'normalizer_order': 6,
                'o3_class': 'C3v',
                'o3_schoenflies': 'C_3v',
                'order': 6
            },
            {
                'centralizer': {'elements': [0, 9], 'node': 'n01'},
                'class_size': 3,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 9, 10, 11, 12, 13, 21, 23]
                        },
                        {
                            'conjugator': 2,
                            'conjugator_symbol': 'C_3^2',
                            'elements': [0, 9, 10, 11, 14, 15, 18, 22]
                        },
                        {
                            'conjugator': 1,
                            'conjugator_symbol': 'C_3',
                            'elements': [0, 9, 10, 11, 16, 17, 19, 20]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C2', 'E', 'S4', 'sd'],
                        'elements': [0, 9, 10, 11, 12, 13, 21, 23],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {
                                'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'C_2', 'C_2', 'C_2', 'S_4', 'S_4^3', 'sigma_d', 'sigma_d']
                    }
                },
                'id': 'n08',
                'index': 3,
                'normal': False,
                'normalizer': {'elements': [0, 9, 10, 11, 12, 13, 21, 23], 'node': 'n08'},
                'normalizer_order': 8,
                'o3_class': 'D2d',
                'o3_schoenflies': 'D_2d',
                'order': 8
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
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C2', 'C3', 'E'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(-1,1), Rational(1,1), Rational(-1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(-1,1), Rational(1,1), Rational(-1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(-1,1), Rational(-1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(-1,1), Rational(-1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_3', 'C_3^2', 'C_3', 'C_3^2', 'C_3', 'C_3^2', 'C_3', 'C_3^2', 'C_2', 'C_2', 'C_2']
                    }
                },
                'id': 'n09',
                'index': 2,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    'node': 'n10'
                },
                'normalizer_order': 24,
                'o3_class': 'T',
                'o3_schoenflies': 'T',
                'order': 12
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
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C2', 'C3', 'E', 'S4', 'sd'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(-1,1), Rational(1,1), Rational(-1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(-1,1), Rational(1,1), Rational(-1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(-1,1), Rational(-1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(-1,1), Rational(-1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {
                                'cartesian': [Rational(-1,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(-1,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {
                                'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': [
                            'E',
                            'C_3',
                            'C_3^2',
                            'C_3',
                            'C_3^2',
                            'C_3',
                            'C_3^2',
                            'C_3',
                            'C_3^2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'S_4',
                            'S_4^3',
                            'S_4',
                            'S_4^3',
                            'S_4',
                            'S_4^3',
                            'sigma_d',
                            'sigma_d',
                            'sigma_d',
                            'sigma_d',
                            'sigma_d',
                            'sigma_d'
                        ]
                    }
                },
                'id': 'n10',
                'index': 1,
                'normal': True,
                'normalizer': {
                    'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    'node': 'n10'
                },
                'normalizer_order': 24,
                'o3_class': 'Td',
                'o3_schoenflies': 'T_d',
                'order': 24
            }
        ]
    },
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 3, '3,1': 2},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 1, '2,1': 0, '2,2': 3, '3,1': 1},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'A1',
            'series': {
                'axial': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 3, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 1, '1,3': 2, '2,1': 1, '2,2': 3, '3,1': 2},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 1, '1,3': 1, '2,1': 0, '2,2': 3, '3,1': 1},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'A2',
            'series': {
                'axial': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 3, 4], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 6, '2,1': 2, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 6, '2,1': 2, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 6, '2,1': 2, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'E',
            'series': {
                'axial': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 3], 'numerator': [1, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 7, '1,3': 12, '2,1': 7, '2,2': 15, '3,1': 12},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 3, '1,2': 7, '1,3': 11, '2,1': 6, '2,2': 15, '3,1': 11},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 12, '2,1': 6, '2,2': 15, '3,1': 12},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'T1',
            'series': {
                'axial': {'denominator': [1, 2, 4], 'numerator': [1, 0, 1, 0, 1]},
                'polar': {'denominator': [1, 2, 4], 'numerator': [1, 0, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 7, '1,3': 12, '2,1': 7, '2,2': 15, '3,1': 12},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 3, '1,2': 7, '1,3': 11, '2,1': 6, '2,2': 15, '3,1': 11},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 12, '2,1': 6, '2,2': 15, '3,1': 12},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'T2',
            'series': {
                'axial': {'denominator': [1, 2, 4], 'numerator': [1, 0, 1, 0, 1]},
                'polar': {'denominator': [1, 2, 4], 'numerator': [1, 0, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 7, '1,3': 12, '2,1': 7, '2,2': 15, '3,1': 12},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 3, '1,2': 7, '1,3': 11, '2,1': 6, '2,2': 15, '3,1': 11},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 12, '2,1': 6, '2,2': 15, '3,1': 12},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial': {'denominator': [1, 2, 4], 'numerator': [1, 0, 1, 0, 1]},
                'polar': {'denominator': [1, 2, 4], 'numerator': [1, 0, 1, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 10, '1,2': 19, '1,3': 32, '2,1': 19, '2,2': 39, '3,1': 32},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 9, '1,2': 19, '1,3': 31, '2,1': 18, '2,2': 39, '3,1': 31},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 10, '1,2': 18, '1,3': 32, '2,1': 18, '2,2': 39, '3,1': 32},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial': {'denominator': [1, 2, 12], 'numerator': [2, 1, 2, 2, 3, 1, 3, 1, 3, 2, 2, 1, 2]},
                'polar': {'denominator': [1, 2, 12], 'numerator': [2, 1, 2, 3, 2, 1, 3, 2, 2, 2, 2, 2, 1]}
            }
        }
    ]
}
