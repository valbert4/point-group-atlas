# O (O): data/json/O.json as a Python dict of SymPy values.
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
                'irreps': ['T1'],
                'kind': 'polar',
                'name': 'p_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['T1'],
                'kind': 'polar',
                'name': 'p_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['T1'],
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
                'irreps': ['T1'],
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
                'irreps': ['T2'],
                'kind': 'polar',
                'name': 'f_z(x2-y2)',
                'poly': {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['A2'],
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
                        'irrep': 'T1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'polar-1',
                'kind': 'polar',
                'multiplicities': {'T1': 1},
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
                'id': 'polar-3',
                'kind': 'polar',
                'multiplicities': {'A2': 1, 'T1': 2, 'T2': 1},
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
                'id': 'axial-2',
                'kind': 'axial',
                'multiplicities': {'A1': 1, 'E': 1, 'T2': 1},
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
                        'irrep': 'A2',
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
                        'irrep': 'T1',
                        'multiplicity': 3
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
                        'irrep': 'T2',
                        'multiplicity': 2
                    }
                ],
                'dim': 18,
                'id': 'piezoelectric',
                'kind': 'polar',
                'multiplicities': {'A2': 1, 'E': 1, 'T1': 3, 'T2': 2},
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
                'angle': [1, 4],
                'axis_order_n': 4,
                'axis_type': 'rotation-axis',
                'centralizer_order': 4,
                'det': 1,
                'display': '6C_{4}',
                'element_order': 4,
                'id': 'C4',
                'inverse_class': 'C4',
                'label': '6C_4',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                'power_map': 'C23',
                'power_maps': {'2': 'C23', '3': 'C4'},
                'size': 6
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
                'id': 'C23',
                'inverse_class': 'C23',
                'label': '3C_2',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                'power_map': 'E',
                'power_maps': {'2': 'E', '3': 'C23'},
                'size': 3
            },
            {
                'ambivalent': True,
                'angle': [1, 2],
                'axis_order_n': 2,
                'axis_type': 'rotation-axis',
                'centralizer_order': 4,
                'det': 1,
                'display': '6C_{2}',
                'element_order': 2,
                'id': 'C26',
                'inverse_class': 'C26',
                'label': '6C_2',
                'pole': {'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'E',
                'power_maps': {'2': 'E', '3': 'C26'},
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
                'chi': [Rational(1,1), Rational(-1,1), Rational(1,1), Rational(1,1), Rational(-1,1)],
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
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
                        [[Rational(-1,1)]],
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
                'chi': [Rational(2,1), Rational(0,1), Rational(-1,1), Rational(2,1), Rational(0,1)],
                'conjugate_of': None,
                'dim': 2,
                'display': 'E',
                'frobenius_schur': 1,
                'id': 'E',
                'image': 'C_3v',
                'kernel': 'n05',
                'label': 'E',
                'matrices': {
                    'by_element': [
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
                        'cosets': [0, 3, 5],
                        'degree': 3,
                        'method': 'perm-dft',
                        'note': 'D_kl(g) = (1/n) sum_i zeta_n^{i k - sigma_g(i) l}',
                        'subgroup_elements': [0, 1, 2, 15, 16, 17, 21, 23],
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
                'bilbao': 'Gamma_4',
                'chi': [Rational(3,1), Rational(1,1), Rational(0,1), Rational(-1,1), Rational(-1,1)],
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
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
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
                        'basis': 'the Cartesian frame of CONVENTIONS.md section 3',
                        'method': 'defining',
                        'note': 'D(g) = P(g) = elements.items[g].matrix, in the row-vector convention of CONVENTIONS.md section 4'
                    },
                    'dim': 3,
                    'unitary': True
                },
                'mulliken': 'T_1',
                'pair_label': None
            },
            {
                'bethe': 'Gamma_5',
                'bilbao': 'Gamma_5',
                'chi': [Rational(3,1), Rational(-1,1), Rational(0,1), Rational(-1,1), Rational(1,1)],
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
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(-1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)],
                            [Rational(1,1), Rational(0,1), Rational(0,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(-1,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)]
                        ],
                        [
                            [Rational(-1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)],
                            [Rational(0,1), Rational(-1,1), Rational(0,1)]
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
                        'by': 'A2',
                        'from': 'T1',
                        'method': 'twist',
                        'note': 'D = D^from (x) lambda, lambda 1-dimensional'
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
                'angle': [1, 4],
                'class_id': 'C4',
                'class_label': '6C_4',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 4]}},
                'index': 1,
                'inverse': 2,
                'matrix': [
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 1, 'name': 'C_4(1)^+', 'root': 'C_4', 'sense': '+'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                'symbol': 'C_4'
            },
            {
                'angle': [3, 4],
                'class_id': 'C4',
                'class_label': '6C_4',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-1, 4]}},
                'index': 2,
                'inverse': 1,
                'matrix': [
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 1, 'name': 'C_4(1)^-', 'root': 'C_4', 'sense': '-'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                'symbol': 'C_4^3'
            },
            {
                'angle': [1, 4],
                'class_id': 'C4',
                'class_label': '6C_4',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [0, 1]}},
                'index': 3,
                'inverse': 4,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 2, 'name': 'C_4(2)^+', 'root': 'C_4', 'sense': '+'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'C_4'
            },
            {
                'angle': [3, 4],
                'class_id': 'C4',
                'class_label': '6C_4',
                'det': 1,
                'euler': {'alpha': {'turn': [1, 2]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 2]}},
                'index': 4,
                'inverse': 3,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 2, 'name': 'C_4(2)^-', 'root': 'C_4', 'sense': '-'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'C_4^3'
            },
            {
                'angle': [1, 4],
                'class_id': 'C4',
                'class_label': '6C_4',
                'det': 1,
                'euler': {'alpha': {'turn': [1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [-1, 4]}},
                'index': 5,
                'inverse': 6,
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 3, 'name': 'C_4(3)^+', 'root': 'C_4', 'sense': '+'},
                'order': 4,
                'pole': {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'C_4'
            },
            {
                'angle': [3, 4],
                'class_id': 'C4',
                'class_label': '6C_4',
                'det': 1,
                'euler': {'alpha': {'turn': [-1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 4]}},
                'index': 6,
                'inverse': 5,
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 3, 'axis_index': 3, 'name': 'C_4(3)^-', 'root': 'C_4', 'sense': '-'},
                'order': 4,
                'pole': {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'C_4^3'
            },
            {
                'angle': [1, 3],
                'class_id': 'C3',
                'class_label': '8C_3',
                'det': 1,
                'euler': {'alpha': {'turn': [-1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 2]}},
                'index': 7,
                'inverse': 8,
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
                'index': 8,
                'inverse': 7,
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
                'index': 9,
                'inverse': 10,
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
                'index': 10,
                'inverse': 9,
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
                'index': 11,
                'inverse': 12,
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
                'index': 12,
                'inverse': 11,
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
                'index': 13,
                'inverse': 14,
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
                'index': 14,
                'inverse': 13,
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
                'class_id': 'C23',
                'class_label': '3C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 2]}},
                'index': 15,
                'inverse': 15,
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
                'class_id': 'C23',
                'class_label': '3C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [0, 1]}},
                'index': 16,
                'inverse': 16,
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
                'class_id': 'C23',
                'class_label': '3C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [1, 2]}},
                'index': 17,
                'inverse': 17,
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
                'angle': [1, 2],
                'class_id': 'C26',
                'class_label': '6C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 2]}},
                'index': 18,
                'inverse': 18,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 6, 'axis_index': 1, 'name': 'C_2(1)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(-1,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C26',
                'class_label': '6C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [-1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [-1, 4]}},
                'index': 19,
                'inverse': 19,
                'matrix': [
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 6, 'axis_index': 2, 'name': 'C_2(2)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(0,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C26',
                'class_label': '6C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [1, 4]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [1, 4]}},
                'index': 20,
                'inverse': 20,
                'matrix': [
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 6, 'axis_index': 3, 'name': 'C_2(3)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C26',
                'class_label': '6C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [1, 4]}},
                'index': 21,
                'inverse': 21,
                'matrix': [
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 6, 'axis_index': 4, 'name': 'C_2(4)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C26',
                'class_label': '6C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [1, 2]}, 'beta': {'turn': [1, 4]}, 'gamma': {'turn': [0, 1]}},
                'index': 22,
                'inverse': 22,
                'matrix': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)]
                ],
                'operation': {'axis_count': 6, 'axis_index': 5, 'name': 'C_2(5)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 2],
                'class_id': 'C26',
                'class_label': '6C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [1, 2]}, 'gamma': {'turn': [-1, 4]}},
                'index': 23,
                'inverse': 23,
                'matrix': [
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 6, 'axis_index': 6, 'name': 'C_2(6)', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            }
        ],
        'multiplication_table': [
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
            [1, 15, 0, 13, 7, 10, 12, 18, 5, 3, 19, 4, 20, 22, 6, 2, 23, 21, 11, 8, 14, 16, 9, 17],
            [2, 0, 15, 9, 11, 8, 14, 4, 19, 22, 5, 18, 6, 3, 20, 1, 21, 23, 7, 10, 12, 17, 13, 16],
            [3, 12, 8, 16, 0, 13, 9, 6, 23, 19, 1, 5, 21, 20, 2, 18, 4, 22, 17, 7, 11, 10, 15, 14],
            [4, 10, 14, 0, 16, 11, 7, 19, 2, 6, 21, 20, 1, 5, 23, 22, 3, 18, 15, 9, 13, 12, 17, 8],
            [5, 13, 11, 8, 10, 17, 0, 1, 18, 2, 22, 21, 3, 23, 4, 20, 19, 6, 12, 15, 16, 9, 14, 7],
            [6, 7, 9, 12, 14, 0, 17, 23, 3, 21, 4, 2, 18, 1, 22, 19, 20, 5, 8, 16, 15, 11, 10, 13],
            [7, 19, 6, 1, 23, 4, 18, 8, 0, 12, 16, 14, 15, 10, 17, 9, 13, 11, 2, 3, 22, 20, 21, 5],
            [8, 3, 18, 19, 5, 23, 2, 0, 7, 15, 13, 17, 9, 16, 11, 12, 10, 14, 6, 1, 21, 22, 20, 4],
            [9, 6, 19, 21, 2, 3, 22, 14, 16, 10, 0, 8, 17, 12, 15, 7, 11, 13, 23, 4, 18, 5, 1, 20],
            [10, 22, 4, 5, 19, 21, 1, 15, 11, 0, 9, 16, 13, 17, 7, 14, 8, 12, 20, 2, 23, 3, 6, 18],
            [11, 5, 20, 2, 21, 18, 4, 10, 15, 14, 17, 12, 0, 8, 16, 13, 9, 7, 1, 22, 3, 6, 23, 19],
            [12, 18, 3, 20, 6, 1, 21, 17, 13, 16, 7, 0, 11, 15, 9, 8, 14, 10, 5, 23, 2, 4, 19, 22],
            [13, 20, 5, 23, 1, 22, 3, 12, 17, 8, 15, 10, 16, 14, 0, 11, 7, 9, 21, 18, 4, 19, 2, 6],
            [14, 4, 22, 6, 20, 2, 23, 16, 9, 17, 11, 15, 7, 0, 13, 10, 12, 8, 19, 21, 1, 18, 5, 3],
            [15, 2, 1, 22, 18, 19, 20, 11, 10, 13, 8, 7, 14, 9, 12, 0, 17, 16, 4, 5, 6, 23, 3, 21],
            [16, 21, 23, 4, 3, 20, 19, 9, 14, 7, 12, 13, 10, 11, 8, 17, 0, 15, 22, 6, 5, 1, 18, 2],
            [17, 23, 21, 18, 22, 6, 5, 13, 12, 11, 14, 9, 8, 7, 10, 16, 15, 0, 3, 20, 19, 2, 4, 1],
            [18, 8, 12, 15, 17, 7, 11, 5, 1, 20, 23, 6, 2, 19, 21, 3, 22, 4, 0, 13, 9, 14, 16, 10],
            [19, 9, 7, 10, 8, 16, 15, 2, 4, 1, 3, 23, 22, 21, 18, 6, 5, 20, 14, 0, 17, 13, 12, 11],
            [20, 11, 13, 14, 12, 15, 16, 21, 22, 23, 18, 1, 4, 2, 3, 5, 6, 19, 10, 17, 0, 7, 8, 9],
            [21, 17, 16, 11, 9, 12, 10, 22, 20, 4, 6, 3, 5, 18, 19, 23, 2, 1, 13, 14, 8, 0, 7, 15],
            [22, 14, 10, 17, 15, 9, 13, 20, 21, 5, 2, 19, 23, 6, 1, 4, 18, 3, 16, 11, 7, 8, 0, 12],
            [23, 16, 17, 7, 13, 14, 8, 3, 6, 18, 20, 22, 19, 4, 5, 21, 1, 2, 9, 12, 10, 15, 11, 0]
        ]
    },
    'fundamental_domain': {
        'cell': {
            'facets': [
                {
                    'angle': [1, 4],
                    'distance': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    'element': 1,
                    'inverse': 2,
                    'unit_axis': [Rational(0,1), Rational(0,1), Rational(1,1)]
                },
                {
                    'angle': [1, 4],
                    'distance': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    'element': 3,
                    'inverse': 4,
                    'unit_axis': [Rational(0,1), Rational(1,1), Rational(0,1)]
                },
                {
                    'angle': [1, 4],
                    'distance': (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    'element': 5,
                    'inverse': 6,
                    'unit_axis': [Rational(1,1), Rational(0,1), Rational(0,1)]
                },
                {
                    'angle': [1, 3],
                    'distance': (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                    'element': 7,
                    'inverse': 8,
                    'unit_axis': [
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12)))
                    ]
                },
                {
                    'angle': [1, 3],
                    'distance': (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                    'element': 9,
                    'inverse': 10,
                    'unit_axis': [
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12)))
                    ]
                },
                {
                    'angle': [1, 3],
                    'distance': (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                    'element': 11,
                    'inverse': 12,
                    'unit_axis': [
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(-2,3)*exp(2*pi*I*Rational(1,12)) + Rational(1,3)*exp(2*pi*I*Rational(3,12)))
                    ]
                },
                {
                    'angle': [1, 3],
                    'distance': (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                    'element': 13,
                    'inverse': 14,
                    'unit_axis': [
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12))),
                        (Rational(2,3)*exp(2*pi*I*Rational(1,12)) + Rational(-1,3)*exp(2*pi*I*Rational(3,12)))
                    ]
                }
            ],
            'shape': 'truncated cube',
            'vertices': [
                [
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,8)) + Rational(-1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(3,1) + Rational(-2,1)*exp(2*pi*I*Rational(1,8)) + Rational(2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8)))
                ],
                [
                    (Rational(-3,1) + Rational(2,1)*exp(2*pi*I*Rational(1,8)) + Rational(-2,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8))),
                    (Rational(1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,8)) + Rational(1,1)*exp(2*pi*I*Rational(3,8)))
                ]
            ]
        },
        'components': ['proper', 'improper'],
        'harmonics': {
            'blocks': 'rotation/O#/subduction_basis',
            'count': [
                {'J': 0, 'harmonics': 1, 'invariants': 1, 'p': 1},
                {'J': 0, 'harmonics': 1, 'invariants': 1, 'p': -1},
                {'J': 1, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 1, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 2, 'harmonics': 0, 'invariants': 0, 'p': 1},
                {'J': 2, 'harmonics': 0, 'invariants': 0, 'p': -1},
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
                {'J': 9, 'harmonics': 19, 'invariants': 1, 'p': 1},
                {'J': 9, 'harmonics': 19, 'invariants': 1, 'p': -1},
                {'J': 10, 'harmonics': 21, 'invariants': 1, 'p': 1},
                {'J': 10, 'harmonics': 21, 'invariants': 1, 'p': -1}
            ],
            'determinant': 'A1',
            'euler': 'rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler',
            'generating_function': {
                'denominator': [4, 4, 6, 6],
                'numerators': [
                    {
                        'coefficients': [1, 0, 0, 0, 7, 0, 11, 0, 0, 19, -19, 0, 0, -11, 0, -7, 0, 0, 0, -1],
                        'irrep_id': 'A1',
                        'parity': '(-1)^J'
                    },
                    {
                        'coefficients': [1, 0, 0, 0, 7, 0, 11, 0, 0, 19, -19, 0, 0, -11, 0, -7, 0, 0, 0, -1],
                        'irrep_id': 'A1',
                        'parity': '-(-1)^J'
                    }
                ]
            },
            'norm': {
                'divisor': {'coefficient': 2, 'constant': 1, 'index_symbol': 'J'},
                'rule': 'the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)',
                'volume': 'rotation/O#/fundamental_domain/volumes/domain'
            },
            'rule': "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
            'trivial': 'A1'
        },
        'space': {
            'lens': {'reason': 'not-defined-for-family', 'value': None},
            'name': 'truncated-cube space'
        },
        'volumes': {
            'cell': {'coefficient': [1, 3], 'dimension': 3, 'pi_power': 2},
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
            {'jahn': 'e[V2]', 'properties': ['optical activity'], 'spaces': ['axial-2']},
            {
                'jahn': '{V2}V',
                'properties': ['the dielectric tensor to first order in the wave vector'],
                'spaces': ['polar-1', 'axial-2']
            },
            {
                'jahn': 'V3',
                'properties': ['the real part of the second-order susceptibility'],
                'spaces': ['polar-1', 'axial-2', 'piezoelectric']
            }
        ],
        'alternative_names': [],
        'altmann_T': 69,
        'automorphisms': {
            'class_orbits': [['E'], ['C4'], ['C3'], ['C23'], ['C26']],
            'induced_class_orbits': [['E'], ['C4'], ['C3'], ['C23'], ['C26']],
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
        'conway_smith': '+O',
        'crystal_family': 'cubic',
        'crystal_system': 'cubic',
        'crystallographic': True,
        'determinant_character': 'A1',
        'family': {'reason': 'not-defined-for-family', 'value': None},
        'gap_smallgroup_id': [24, 12],
        'hermann_mauguin': '432',
        'hk': {'reason': 'not-defined-for-family', 'value': None},
        'ihrig_golubitsky': 'O',
        'lattices': [
            {'bravais': 'cP', 'holohedry': 'O_h'},
            {'bravais': 'cI', 'holohedry': 'O_h'},
            {'bravais': 'cF', 'holohedry': 'O_h'}
        ],
        'laue_class': {'index': 2, 'schoenflies': 'O_h'},
        'normalizer': {'index': 2, 'schoenflies': 'O_h'},
        'o3_conjugates': [],
        'olive': 'O',
        'orbifold': '432',
        'order': 24,
        'polar': False,
        'principal_axis': {'reason': 'not-defined-for-family', 'value': None},
        'product_form': {
            'count': {'direct': 0, 'semidirect': 2},
            'decomposable': True,
            'direct': [],
            'rotation_subgroup': {
                'improper_complements': [],
                'index': 1,
                'node': 'n10',
                'o3_class': 'O',
                'schoenflies': 'O'
            },
            'semidirect': [
                {
                    'H': {
                        'class_ids': ['C23', 'C3', 'E'],
                        'class_size': 1,
                        'node': 'n09',
                        'o3_class': 'T',
                        'order': 12,
                        'schoenflies': 'T'
                    },
                    'K': {
                        'class_ids': ['C26', 'E'],
                        'class_size': 6,
                        'node': 'n02',
                        'o3_class': 'C2',
                        'order': 2,
                        'schoenflies': 'C_2'
                    },
                    'symbol': 'T : C_2'
                },
                {
                    'H': {
                        'class_ids': ['C23', 'E'],
                        'class_size': 1,
                        'node': 'n05',
                        'o3_class': 'D2',
                        'order': 4,
                        'schoenflies': 'D_2'
                    },
                    'K': {
                        'class_ids': ['C26', 'C3', 'E'],
                        'class_size': 4,
                        'node': 'n07',
                        'o3_class': 'D3',
                        'order': 6,
                        'schoenflies': 'D_3'
                    },
                    'symbol': 'D_2 : D_3'
                }
            ]
        },
        'rotation_subgroup': 'O',
        'schoenflies': 'O',
        'schur_multiplier': {'invariants': [2], 'order': 2, 'other_classes': 0, 'spinor_class': 'nontrivial'},
        'symmetry_number': 24,
        'type': 'I'
    },
    'invariants': {
        'hilbert_series': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
        'polynomial_ring': False,
        'polynomials': [
            {
                'degree': 2,
                'generator': True,
                'poly': {'0,0,2': Rational(1,1), '0,2,0': Rational(1,1), '2,0,0': Rational(1,1)},
                'primary': True
            },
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
            },
            {
                'degree': 6,
                'generator': True,
                'poly': {
                    '0,0,6': Rational(2,1),
                    '0,2,4': Rational(-15,1),
                    '0,4,2': Rational(-15,1),
                    '0,6,0': Rational(2,1),
                    '2,0,4': Rational(-15,1),
                    '2,2,2': Rational(180,1),
                    '2,4,0': Rational(-15,1),
                    '4,0,2': Rational(-15,1),
                    '4,2,0': Rational(-15,1),
                    '6,0,0': Rational(2,1)
                },
                'primary': True
            },
            {
                'degree': 9,
                'generator': True,
                'poly': {
                    '1,3,5': Rational(-1,1),
                    '1,5,3': Rational(1,1),
                    '3,1,5': Rational(1,1),
                    '3,5,1': Rational(-1,1),
                    '5,1,3': Rational(-1,1),
                    '5,3,1': Rational(1,1)
                },
                'primary': False
            }
        ],
        'vector_pairs': [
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
                'kinds': ['polar', 'axial'],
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
        'file': 'data/level_couplings/O.json.gz',
        'levels': [
            {
                'dimension': 1,
                'level': 'A1',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 0, 0, 0, 1]}, 'polar': {'count': [1, 0, 0, 0, 1]}},
                'series': {
                    'axial': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'A2',
                'operators': {'terms': [{'irrep': 'A1', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 0, 'operator_span': 0, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 0, 0, 0, 1]}, 'polar': {'count': [1, 0, 0, 0, 1]}},
                'series': {
                    'axial': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'first_rank_splitting': 2,
                    'g_matrix_rank': 0,
                    'octupolar': 1,
                    'operator_span': 0,
                    'splits_first_order': {'axial': [2], 'polar': [2]}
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
                'rows': {'axial': {'count': [1, 1, 2, 2, 4]}, 'polar': {'count': [1, 1, 2, 2, 4]}},
                'series': {
                    'axial': {'denominator': [1, 4], 'numerator': [1, 0, 1, 0, 1]},
                    'polar': {'denominator': [1, 4], 'numerator': [1, 0, 1, 0, 1]}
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
                'rows': {'axial': {'count': [1, 1, 2, 2, 4]}, 'polar': {'count': [1, 1, 2, 2, 4]}},
                'series': {
                    'axial': {'denominator': [1, 4], 'numerator': [1, 0, 1, 0, 1]},
                    'polar': {'denominator': [1, 4], 'numerator': [1, 0, 1, 0, 1]}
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
                'rows': {'axial': {'count': [1, 1, 2, 2, 4]}, 'polar': {'count': [1, 1, 2, 2, 4]}},
                'series': {
                    'axial': {'denominator': [1, 4], 'numerator': [1, 0, 1, 0, 1]},
                    'polar': {'denominator': [1, 4], 'numerator': [1, 0, 1, 0, 1]}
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
                'rows': {'axial': {'count': [2, 3, 5, 7, 10]}, 'polar': {'count': [2, 3, 5, 7, 10]}},
                'series': {
                    'axial': {'denominator': [1, 12], 'numerator': [2, 1, 2, 2, 3, 1, 3, 1, 3, 2, 2, 1, 2]},
                    'polar': {'denominator': [1, 12], 'numerator': [2, 1, 2, 2, 3, 1, 3, 1, 3, 2, 2, 1, 2]}
                }
            }
        ]
    },
    'orbifold': {
        'area': [1, 6],
        'cone_points': [
            {
                'direction': [Rational(0,1), Rational(0,1), Rational(1,1)],
                'orbit': 3,
                'order': 4,
                'stabilizer_node': 'n04',
                'vertex': 0
            },
            {
                'direction': [Rational(1,1), Rational(0,1), Rational(1,1)],
                'orbit': 1,
                'order': 2,
                'stabilizer_node': 'n02',
                'vertex': 1
            },
            {
                'direction': [Rational(1,1), Rational(1,1), Rational(1,1)],
                'orbit': 2,
                'order': 3,
                'stabilizer_node': 'n03',
                'vertex': 2
            }
        ],
        'cross_cap': False,
        'euler_characteristic': [1, 12],
        'generic': {'orbit': 0, 'stabilizer_node': 'n00'},
        'mirror': {'reason': 'no-mirror', 'value': None},
        'orientable': True,
        'orientation_space': {
            'base': 'self',
            'seifert': {
                'b': -2,
                'base_orientable': True,
                'euler_number': [1, 12],
                'fibers': [
                    {'alpha': 4, 'beta': 3, 'cone_point': 0},
                    {'alpha': 2, 'beta': 1, 'cone_point': 1},
                    {'alpha': 3, 'beta': 2, 'cone_point': 2}
                ],
                'first_homology_order': 2,
                'genus': 0
            },
            'sheets': 1
        },
        'presentation': {
            'generators': [{'element': 1, 'side': 0}, {'element': 14, 'side': 1}],
            'relators': [
                {'power': 4, 'vertex_class': 0, 'word': [[0, -1]]},
                {'power': 2, 'vertex_class': 1, 'word': [[0, 1], [1, -1]]},
                {'power': 3, 'vertex_class': 2, 'word': [[1, 1]]}
            ]
        },
        'region': {
            'angles': [[1, 2], [1, 2], [2, 3], [1, 2]],
            'contains': {'direction': [Rational(1,1), Rational(2,1), Rational(4,1)], 'element': 0},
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
                    'element': 14,
                    'from': 1,
                    'kind': 'glued',
                    'normal': [Rational(-1,1), Rational(0,1), Rational(1,1)],
                    'partner': 2,
                    'sense': 'reversed',
                    'to': 2
                },
                {
                    'element': 13,
                    'from': 2,
                    'kind': 'glued',
                    'normal': [Rational(0,1), Rational(-1,1), Rational(1,1)],
                    'partner': 1,
                    'sense': 'reversed',
                    'to': 3
                },
                {
                    'element': 2,
                    'from': 3,
                    'kind': 'glued',
                    'normal': [Rational(1,1), Rational(0,1), Rational(0,1)],
                    'partner': 0,
                    'sense': 'reversed',
                    'to': 0
                }
            ],
            'vertex_classes': [
                {'angle_sum': [1, 2], 'order': 4, 'stratum': 'cone point', 'vertices': [0]},
                {'angle_sum': [1, 1], 'order': 2, 'stratum': 'cone point', 'vertices': [1, 3]},
                {'angle_sum': [2, 3], 'order': 3, 'stratum': 'cone point', 'vertices': [2]}
            ],
            'vertices': [
                [Rational(0,1), Rational(0,1), Rational(1,1)],
                [Rational(1,1), Rational(0,1), Rational(1,1)],
                [Rational(1,1), Rational(1,1), Rational(1,1)],
                [Rational(0,1), Rational(1,1), Rational(1,1)]
            ]
        },
        'surface': 'sphere',
        'symbol': 'rotation/O#/group/orbifold'
    },
    'permutation_representations': {
        'actions': [
            {
                'class_cycle_types': [[[1, 24]], [[4, 6]], [[3, 8]], [[2, 12]], [[2, 12]]],
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                'degree': 24,
                'fixed_dimension': 3,
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    [1, 15, 0, 12, 10, 13, 7, 19, 3, 6, 22, 5, 18, 20, 4, 2, 21, 23, 8, 9, 11, 17, 14, 16],
                    [2, 0, 15, 8, 14, 11, 9, 6, 18, 19, 4, 20, 3, 5, 22, 1, 23, 21, 12, 7, 13, 16, 10, 17],
                    [3, 13, 9, 16, 0, 8, 12, 1, 19, 21, 5, 2, 20, 23, 6, 22, 4, 18, 15, 10, 14, 11, 17, 7],
                    [4, 7, 11, 0, 16, 10, 14, 23, 5, 2, 19, 21, 6, 1, 20, 18, 3, 22, 17, 8, 12, 9, 15, 13],
                    [5, 10, 8, 13, 11, 17, 0, 4, 23, 3, 21, 18, 1, 22, 2, 19, 20, 6, 7, 16, 15, 12, 9, 14],
                    [6, 12, 14, 9, 7, 0, 17, 18, 2, 22, 1, 4, 21, 3, 23, 20, 19, 5, 11, 15, 16, 10, 13, 8],
                    [7, 18, 4, 6, 19, 1, 23, 8, 0, 14, 15, 10, 17, 12, 16, 11, 9, 13, 5, 2, 21, 22, 20, 3],
                    [8, 5, 19, 23, 2, 18, 3, 0, 7, 16, 11, 15, 13, 17, 9, 10, 14, 12, 1, 4, 22, 20, 21, 6],
                    [9, 3, 22, 19, 6, 2, 21, 12, 15, 10, 0, 14, 16, 8, 17, 13, 7, 11, 20, 1, 23, 4, 5, 18],
                    [10, 19, 5, 1, 21, 22, 4, 16, 13, 0, 9, 17, 7, 15, 11, 8, 12, 14, 23, 3, 18, 6, 2, 20],
                    [11, 4, 18, 5, 20, 21, 2, 14, 17, 8, 16, 12, 0, 10, 15, 7, 13, 9, 6, 23, 1, 3, 19, 22],
                    [12, 20, 6, 21, 1, 3, 18, 15, 9, 17, 13, 0, 11, 16, 7, 14, 10, 8, 2, 22, 4, 5, 23, 19],
                    [13, 22, 3, 20, 5, 23, 1, 10, 16, 12, 17, 8, 15, 14, 0, 9, 11, 7, 19, 21, 2, 18, 6, 4],
                    [14, 6, 20, 2, 23, 4, 22, 17, 11, 15, 7, 16, 9, 0, 13, 12, 8, 10, 21, 18, 3, 19, 1, 5],
                    [15, 2, 1, 18, 22, 20, 19, 9, 12, 7, 14, 13, 8, 11, 10, 0, 17, 16, 3, 6, 5, 23, 4, 21],
                    [16, 23, 21, 4, 3, 19, 20, 13, 10, 11, 8, 9, 14, 7, 12, 17, 0, 15, 22, 5, 6, 2, 18, 1],
                    [17, 21, 23, 22, 18, 6, 5, 11, 14, 13, 12, 7, 10, 9, 8, 16, 15, 0, 4, 20, 19, 1, 3, 2],
                    [18, 11, 7, 17, 15, 12, 8, 2, 6, 23, 20, 1, 5, 21, 19, 4, 22, 3, 0, 14, 10, 13, 16, 9],
                    [19, 8, 10, 7, 9, 15, 16, 3, 1, 4, 2, 22, 23, 18, 21, 5, 6, 20, 13, 0, 17, 14, 11, 12],
                    [20, 14, 12, 11, 13, 16, 15, 22, 21, 18, 23, 3, 2, 4, 1, 6, 5, 19, 9, 17, 0, 8, 7, 10],
                    [21, 16, 17, 10, 12, 9, 11, 20, 22, 5, 3, 6, 4, 19, 18, 23, 1, 2, 14, 13, 7, 0, 8, 15],
                    [22, 9, 13, 15, 17, 14, 10, 21, 20, 1, 6, 23, 19, 2, 5, 3, 18, 4, 16, 12, 8, 7, 0, 11],
                    [23, 17, 16, 14, 8, 7, 13, 5, 4, 20, 18, 19, 22, 6, 3, 21, 2, 1, 10, 11, 9, 15, 12, 0]
                ],
                'seed': [Rational(1,1), Rational(2,1), Rational(4,1)],
                'shape': {'reason': 'depends-on-the-point', 'value': None},
                'subgroup_node': 'n00',
                'uniform_shapes': ['truncated cube', 'truncated octahedron', 'rhombicuboctahedron', 'snub cube']
            },
            {
                'class_cycle_types': [[[1, 12]], [[4, 3]], [[3, 4]], [[2, 6]], [[1, 2], [2, 5]]],
                'cosets': [0, 1, 2, 3, 4, 5, 6, 9, 10, 13, 14, 16],
                'degree': 12,
                'fixed_dimension': 1,
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    [1, 3, 0, 2, 8, 9, 5, 6, 11, 7, 4, 10],
                    [2, 0, 3, 1, 10, 6, 7, 9, 4, 5, 11, 8],
                    [3, 9, 7, 11, 0, 1, 2, 10, 5, 8, 6, 4],
                    [4, 5, 6, 0, 11, 8, 10, 2, 9, 1, 7, 3],
                    [5, 8, 1, 9, 6, 4, 0, 3, 10, 11, 2, 7],
                    [6, 2, 10, 7, 5, 0, 4, 11, 1, 3, 8, 9],
                    [5, 0, 4, 6, 9, 1, 8, 10, 3, 2, 11, 7],
                    [1, 5, 9, 8, 2, 0, 3, 11, 6, 4, 7, 10],
                    [7, 3, 11, 9, 6, 2, 10, 8, 0, 1, 4, 5],
                    [8, 9, 5, 1, 10, 11, 4, 0, 7, 3, 6, 2],
                    [6, 4, 0, 5, 7, 10, 2, 1, 11, 8, 3, 9],
                    [2, 7, 6, 10, 1, 3, 0, 4, 9, 11, 5, 8],
                    [9, 11, 3, 7, 5, 8, 1, 2, 4, 10, 0, 6],
                    [10, 6, 7, 2, 8, 4, 11, 3, 5, 0, 9, 1],
                    [3, 2, 1, 0, 11, 7, 9, 5, 10, 6, 8, 4],
                    [11, 8, 10, 4, 3, 9, 7, 6, 1, 5, 2, 0],
                    [4, 10, 8, 11, 0, 6, 5, 9, 2, 7, 1, 3],
                    [0, 6, 5, 4, 3, 2, 1, 8, 7, 10, 9, 11],
                    [9, 1, 8, 5, 7, 3, 11, 4, 2, 0, 10, 6],
                    [7, 10, 2, 6, 9, 11, 3, 0, 8, 4, 1, 5],
                    [10, 11, 4, 8, 2, 7, 6, 5, 3, 9, 0, 1],
                    [11, 7, 9, 3, 4, 10, 8, 1, 6, 2, 5, 0],
                    [8, 4, 11, 10, 1, 5, 9, 7, 0, 6, 3, 2]
                ],
                'seed': [Rational(-1,1), Rational(0,1), Rational(1,1)],
                'shape': 'cuboctahedron',
                'subgroup_node': 'n02',
                'uniform_shapes': ['cuboctahedron']
            },
            {
                'class_cycle_types': [[[1, 8]], [[4, 2]], [[1, 2], [3, 2]], [[2, 4]], [[2, 4]]],
                'cosets': [0, 1, 2, 4, 9, 10, 11, 20],
                'degree': 8,
                'fixed_dimension': 1,
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7],
                    [1, 4, 0, 5, 2, 7, 3, 6],
                    [2, 0, 4, 6, 1, 3, 7, 5],
                    [1, 5, 4, 0, 7, 3, 2, 6],
                    [3, 0, 6, 5, 2, 1, 7, 4],
                    [3, 5, 0, 6, 1, 7, 2, 4],
                    [2, 4, 6, 0, 7, 1, 3, 5],
                    [0, 2, 3, 1, 6, 4, 5, 7],
                    [0, 3, 1, 2, 5, 6, 4, 7],
                    [4, 1, 7, 2, 5, 0, 6, 3],
                    [5, 1, 3, 7, 0, 4, 6, 2],
                    [6, 3, 2, 7, 0, 5, 4, 1],
                    [4, 7, 2, 1, 6, 5, 0, 3],
                    [5, 7, 1, 3, 4, 6, 0, 2],
                    [6, 2, 7, 3, 4, 0, 5, 1],
                    [4, 2, 1, 7, 0, 6, 5, 3],
                    [5, 3, 7, 1, 6, 0, 4, 2],
                    [6, 7, 3, 2, 5, 4, 0, 1],
                    [2, 6, 0, 4, 3, 7, 1, 5],
                    [1, 0, 5, 4, 3, 2, 7, 6],
                    [7, 6, 4, 5, 2, 3, 1, 0],
                    [7, 5, 6, 4, 3, 1, 2, 0],
                    [7, 4, 5, 6, 1, 2, 3, 0],
                    [3, 6, 5, 0, 7, 2, 1, 4]
                ],
                'seed': [Rational(-1,1), Rational(-1,1), Rational(1,1)],
                'shape': 'cube',
                'subgroup_node': 'n03',
                'uniform_shapes': ['cube']
            },
            {
                'class_cycle_types': [[[1, 6]], [[1, 2], [4, 1]], [[3, 2]], [[1, 2], [2, 2]], [[2, 3]]],
                'cosets': [0, 3, 4, 5, 6, 16],
                'degree': 6,
                'fixed_dimension': 1,
                'images': [
                    [0, 1, 2, 3, 4, 5],
                    [0, 4, 3, 1, 2, 5],
                    [0, 3, 4, 2, 1, 5],
                    [1, 5, 0, 3, 4, 2],
                    [2, 0, 5, 3, 4, 1],
                    [3, 1, 2, 5, 0, 4],
                    [4, 1, 2, 0, 5, 3],
                    [2, 4, 3, 0, 5, 1],
                    [3, 5, 0, 2, 1, 4],
                    [1, 3, 4, 0, 5, 2],
                    [3, 0, 5, 1, 2, 4],
                    [2, 3, 4, 5, 0, 1],
                    [4, 5, 0, 1, 2, 3],
                    [1, 4, 3, 5, 0, 2],
                    [4, 0, 5, 2, 1, 3],
                    [0, 2, 1, 4, 3, 5],
                    [5, 2, 1, 3, 4, 0],
                    [5, 1, 2, 4, 3, 0],
                    [2, 5, 0, 4, 3, 1],
                    [3, 2, 1, 0, 5, 4],
                    [4, 2, 1, 5, 0, 3],
                    [5, 3, 4, 1, 2, 0],
                    [1, 0, 5, 4, 3, 2],
                    [5, 4, 3, 2, 1, 0]
                ],
                'seed': [Rational(0,1), Rational(0,1), Rational(1,1)],
                'shape': 'octahedron',
                'subgroup_node': 'n04',
                'uniform_shapes': ['octahedron']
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
                'class_cycle_types': [[[1, 24]], [[4, 6]], [[3, 8]], [[2, 12]], [[2, 12]]],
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
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                    [1, 15, 0, 12, 10, 13, 7, 19, 3, 6, 22, 5, 18, 20, 4, 2, 21, 23, 8, 9, 11, 17, 14, 16],
                    [2, 0, 15, 8, 14, 11, 9, 6, 18, 19, 4, 20, 3, 5, 22, 1, 23, 21, 12, 7, 13, 16, 10, 17],
                    [3, 13, 9, 16, 0, 8, 12, 1, 19, 21, 5, 2, 20, 23, 6, 22, 4, 18, 15, 10, 14, 11, 17, 7],
                    [4, 7, 11, 0, 16, 10, 14, 23, 5, 2, 19, 21, 6, 1, 20, 18, 3, 22, 17, 8, 12, 9, 15, 13],
                    [5, 10, 8, 13, 11, 17, 0, 4, 23, 3, 21, 18, 1, 22, 2, 19, 20, 6, 7, 16, 15, 12, 9, 14],
                    [6, 12, 14, 9, 7, 0, 17, 18, 2, 22, 1, 4, 21, 3, 23, 20, 19, 5, 11, 15, 16, 10, 13, 8],
                    [7, 18, 4, 6, 19, 1, 23, 8, 0, 14, 15, 10, 17, 12, 16, 11, 9, 13, 5, 2, 21, 22, 20, 3],
                    [8, 5, 19, 23, 2, 18, 3, 0, 7, 16, 11, 15, 13, 17, 9, 10, 14, 12, 1, 4, 22, 20, 21, 6],
                    [9, 3, 22, 19, 6, 2, 21, 12, 15, 10, 0, 14, 16, 8, 17, 13, 7, 11, 20, 1, 23, 4, 5, 18],
                    [10, 19, 5, 1, 21, 22, 4, 16, 13, 0, 9, 17, 7, 15, 11, 8, 12, 14, 23, 3, 18, 6, 2, 20],
                    [11, 4, 18, 5, 20, 21, 2, 14, 17, 8, 16, 12, 0, 10, 15, 7, 13, 9, 6, 23, 1, 3, 19, 22],
                    [12, 20, 6, 21, 1, 3, 18, 15, 9, 17, 13, 0, 11, 16, 7, 14, 10, 8, 2, 22, 4, 5, 23, 19],
                    [13, 22, 3, 20, 5, 23, 1, 10, 16, 12, 17, 8, 15, 14, 0, 9, 11, 7, 19, 21, 2, 18, 6, 4],
                    [14, 6, 20, 2, 23, 4, 22, 17, 11, 15, 7, 16, 9, 0, 13, 12, 8, 10, 21, 18, 3, 19, 1, 5],
                    [15, 2, 1, 18, 22, 20, 19, 9, 12, 7, 14, 13, 8, 11, 10, 0, 17, 16, 3, 6, 5, 23, 4, 21],
                    [16, 23, 21, 4, 3, 19, 20, 13, 10, 11, 8, 9, 14, 7, 12, 17, 0, 15, 22, 5, 6, 2, 18, 1],
                    [17, 21, 23, 22, 18, 6, 5, 11, 14, 13, 12, 7, 10, 9, 8, 16, 15, 0, 4, 20, 19, 1, 3, 2],
                    [18, 11, 7, 17, 15, 12, 8, 2, 6, 23, 20, 1, 5, 21, 19, 4, 22, 3, 0, 14, 10, 13, 16, 9],
                    [19, 8, 10, 7, 9, 15, 16, 3, 1, 4, 2, 22, 23, 18, 21, 5, 6, 20, 13, 0, 17, 14, 11, 12],
                    [20, 14, 12, 11, 13, 16, 15, 22, 21, 18, 23, 3, 2, 4, 1, 6, 5, 19, 9, 17, 0, 8, 7, 10],
                    [21, 16, 17, 10, 12, 9, 11, 20, 22, 5, 3, 6, 4, 19, 18, 23, 1, 2, 14, 13, 7, 0, 8, 15],
                    [22, 9, 13, 15, 17, 14, 10, 21, 20, 1, 6, 23, 19, 2, 5, 3, 18, 4, 16, 12, 8, 7, 0, 11],
                    [23, 17, 16, 14, 8, 7, 13, 5, 4, 20, 18, 19, 22, 6, 3, 21, 2, 1, 10, 11, 9, 15, 12, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(16,21), 'size': 1},
                    {'copy': 2, 'cos': Rational(16,21), 'size': 1},
                    {'copy': 3, 'cos': Rational(4,21), 'size': 1},
                    {'copy': 4, 'cos': Rational(4,21), 'size': 1},
                    {'copy': 5, 'cos': Rational(1,21), 'size': 1},
                    {'copy': 6, 'cos': Rational(1,21), 'size': 1},
                    {'copy': 7, 'cos': Rational(-10,21), 'size': 1},
                    {'copy': 8, 'cos': Rational(-10,21), 'size': 1},
                    {'copy': 9, 'cos': Rational(-2,7), 'size': 1},
                    {'copy': 10, 'cos': Rational(-2,7), 'size': 1},
                    {'copy': 11, 'cos': Rational(2,21), 'size': 1},
                    {'copy': 12, 'cos': Rational(2,21), 'size': 1},
                    {'copy': 13, 'cos': Rational(2,3), 'size': 1},
                    {'copy': 14, 'cos': Rational(2,3), 'size': 1},
                    {'copy': 15, 'cos': Rational(11,21), 'size': 1},
                    {'copy': 16, 'cos': Rational(-13,21), 'size': 1},
                    {'copy': 17, 'cos': Rational(-19,21), 'size': 1},
                    {'copy': 18, 'cos': Rational(-4,7), 'size': 1},
                    {'copy': 19, 'cos': Rational(-17,21), 'size': 1},
                    {'copy': 20, 'cos': Rational(5,7), 'size': 1},
                    {'copy': 21, 'cos': Rational(-20,21), 'size': 1},
                    {'copy': 22, 'cos': Rational(4,21), 'size': 1},
                    {'copy': 23, 'cos': Rational(-4,7), 'size': 1}
                ],
                'rank': 24,
                'site_node': 'n00',
                'subgroup_node': 'n00',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(4,1)],
                    [Rational(-2,1), Rational(1,1), Rational(4,1)],
                    [Rational(2,1), Rational(-1,1), Rational(4,1)],
                    [Rational(4,1), Rational(2,1), Rational(-1,1)],
                    [Rational(-4,1), Rational(2,1), Rational(1,1)],
                    [Rational(1,1), Rational(-4,1), Rational(2,1)],
                    [Rational(1,1), Rational(4,1), Rational(-2,1)],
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
                    [Rational(-4,1), Rational(-2,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(-4,1), Rational(-2,1)],
                    [Rational(-1,1), Rational(4,1), Rational(2,1)],
                    [Rational(-2,1), Rational(-1,1), Rational(-4,1)],
                    [Rational(4,1), Rational(-2,1), Rational(1,1)],
                    [Rational(2,1), Rational(1,1), Rational(-4,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 12]], [[2, 2], [4, 2]], [[3, 4]], [[1, 4], [2, 4]], [[2, 6]]],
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
                'cosets': [0, 1, 3, 4, 5, 6, 7, 8, 9, 12, 16, 21],
                'degree': 12,
                'figure': {'kind': 'line', 'vector': [Rational(1,1), Rational(2,1), Rational(0,1)]},
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    [1, 0, 9, 7, 8, 6, 4, 2, 5, 3, 11, 10],
                    [1, 0, 7, 9, 6, 8, 5, 3, 4, 2, 11, 10],
                    [2, 8, 10, 0, 7, 9, 1, 4, 11, 5, 3, 6],
                    [3, 6, 0, 10, 7, 9, 11, 4, 1, 5, 2, 8],
                    [4, 7, 8, 6, 10, 0, 3, 11, 2, 1, 5, 9],
                    [5, 9, 8, 6, 0, 10, 3, 1, 2, 11, 4, 7],
                    [6, 3, 5, 4, 1, 11, 7, 0, 9, 10, 8, 2],
                    [7, 4, 11, 1, 3, 2, 0, 6, 10, 8, 9, 5],
                    [8, 2, 4, 5, 1, 11, 9, 0, 7, 10, 6, 3],
                    [7, 4, 1, 11, 2, 3, 10, 8, 0, 6, 9, 5],
                    [6, 3, 4, 5, 11, 1, 9, 10, 7, 0, 8, 2],
                    [9, 5, 11, 1, 2, 3, 0, 8, 10, 6, 7, 4],
                    [8, 2, 5, 4, 11, 1, 7, 10, 9, 0, 6, 3],
                    [9, 5, 1, 11, 3, 2, 10, 6, 0, 8, 7, 4],
                    [0, 1, 3, 2, 5, 4, 8, 9, 6, 7, 10, 11],
                    [10, 11, 3, 2, 4, 5, 8, 7, 6, 9, 0, 1],
                    [10, 11, 2, 3, 5, 4, 6, 9, 8, 7, 0, 1],
                    [3, 6, 10, 0, 9, 7, 1, 5, 11, 4, 2, 8],
                    [4, 7, 6, 8, 0, 10, 2, 1, 3, 11, 5, 9],
                    [5, 9, 6, 8, 10, 0, 2, 11, 3, 1, 4, 7],
                    [11, 10, 7, 9, 8, 6, 5, 2, 4, 3, 1, 0],
                    [2, 8, 0, 10, 9, 7, 11, 5, 1, 4, 3, 6],
                    [11, 10, 9, 7, 6, 8, 4, 3, 5, 2, 1, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(0,1), 'size': 1},
                    {'copy': 2, 'cos': Rational(4,5), 'size': 2},
                    {'copy': 4, 'cos': Rational(1,5), 'size': 2},
                    {'copy': 6, 'cos': Rational(2,5), 'size': 2},
                    {'copy': 7, 'cos': Rational(2,5), 'size': 2},
                    {'copy': 10, 'cos': Rational(3,5), 'size': 1},
                    {'copy': 11, 'cos': Rational(4,5), 'size': 1}
                ],
                'rank': 8,
                'site_node': 'n00',
                'subgroup_node': 'n01',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(0,1)],
                    [Rational(-1,1), Rational(-2,1), Rational(0,1)],
                    [Rational(-2,1), Rational(1,1), Rational(0,1)],
                    [Rational(2,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(2,1), Rational(-1,1)],
                    [Rational(0,1), Rational(-2,1), Rational(1,1)],
                    [Rational(0,1), Rational(2,1), Rational(1,1)],
                    [Rational(0,1), Rational(-2,1), Rational(-1,1)],
                    [Rational(1,1), Rational(0,1), Rational(2,1)],
                    [Rational(-1,1), Rational(0,1), Rational(-2,1)],
                    [Rational(1,1), Rational(0,1), Rational(-2,1)],
                    [Rational(-1,1), Rational(0,1), Rational(2,1)],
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
                    [Rational(-2,1), Rational(-1,1), Rational(0,1)],
                    [Rational(2,1), Rational(1,1), Rational(0,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 12]], [[4, 3]], [[3, 4]], [[2, 6]], [[1, 2], [2, 5]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 4, 5, 6, 9, 10, 13, 14, 16],
                'degree': 12,
                'figure': {
                    'kind': 'point',
                    'orbit': 1,
                    'vector': [Rational(-1,1), Rational(0,1), Rational(1,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    [1, 3, 0, 2, 8, 9, 5, 6, 11, 7, 4, 10],
                    [2, 0, 3, 1, 10, 6, 7, 9, 4, 5, 11, 8],
                    [3, 9, 7, 11, 0, 1, 2, 10, 5, 8, 6, 4],
                    [4, 5, 6, 0, 11, 8, 10, 2, 9, 1, 7, 3],
                    [5, 8, 1, 9, 6, 4, 0, 3, 10, 11, 2, 7],
                    [6, 2, 10, 7, 5, 0, 4, 11, 1, 3, 8, 9],
                    [5, 0, 4, 6, 9, 1, 8, 10, 3, 2, 11, 7],
                    [1, 5, 9, 8, 2, 0, 3, 11, 6, 4, 7, 10],
                    [7, 3, 11, 9, 6, 2, 10, 8, 0, 1, 4, 5],
                    [8, 9, 5, 1, 10, 11, 4, 0, 7, 3, 6, 2],
                    [6, 4, 0, 5, 7, 10, 2, 1, 11, 8, 3, 9],
                    [2, 7, 6, 10, 1, 3, 0, 4, 9, 11, 5, 8],
                    [9, 11, 3, 7, 5, 8, 1, 2, 4, 10, 0, 6],
                    [10, 6, 7, 2, 8, 4, 11, 3, 5, 0, 9, 1],
                    [3, 2, 1, 0, 11, 7, 9, 5, 10, 6, 8, 4],
                    [11, 8, 10, 4, 3, 9, 7, 6, 1, 5, 2, 0],
                    [4, 10, 8, 11, 0, 6, 5, 9, 2, 7, 1, 3],
                    [0, 6, 5, 4, 3, 2, 1, 8, 7, 10, 9, 11],
                    [9, 1, 8, 5, 7, 3, 11, 4, 2, 0, 10, 6],
                    [7, 10, 2, 6, 9, 11, 3, 0, 8, 4, 1, 5],
                    [10, 11, 4, 8, 2, 7, 6, 5, 3, 9, 0, 1],
                    [11, 7, 9, 3, 4, 10, 8, 1, 6, 2, 5, 0],
                    [8, 4, 11, 10, 1, 5, 9, 7, 0, 6, 3, 2]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(1,2), 'size': 2},
                    {'copy': 2, 'cos': Rational(1,2), 'size': 2},
                    {'copy': 3, 'cos': Rational(0,1), 'size': 2},
                    {'copy': 7, 'cos': Rational(-1,2), 'size': 2},
                    {'copy': 9, 'cos': Rational(-1,2), 'size': 2},
                    {'copy': 11, 'cos': Rational(-1,1), 'size': 1}
                ],
                'rank': 7,
                'site_node': 'n02',
                'subgroup_node': 'n02',
                'vertex_shape': 'cuboctahedron',
                'vertices': [
                    [Rational(-1,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(1,1)],
                    [Rational(0,1), Rational(1,1), Rational(1,1)],
                    [Rational(1,1), Rational(0,1), Rational(1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(-1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(-1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(-1,1)],
                    [Rational(1,1), Rational(0,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 8]], [[4, 2]], [[1, 2], [3, 2]], [[2, 4]], [[2, 4]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5], [6], [7]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 4, 9, 10, 11, 20],
                'degree': 8,
                'figure': {
                    'kind': 'point',
                    'orbit': 2,
                    'vector': [Rational(-1,1), Rational(-1,1), Rational(1,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7],
                    [1, 4, 0, 5, 2, 7, 3, 6],
                    [2, 0, 4, 6, 1, 3, 7, 5],
                    [1, 5, 4, 0, 7, 3, 2, 6],
                    [3, 0, 6, 5, 2, 1, 7, 4],
                    [3, 5, 0, 6, 1, 7, 2, 4],
                    [2, 4, 6, 0, 7, 1, 3, 5],
                    [0, 2, 3, 1, 6, 4, 5, 7],
                    [0, 3, 1, 2, 5, 6, 4, 7],
                    [4, 1, 7, 2, 5, 0, 6, 3],
                    [5, 1, 3, 7, 0, 4, 6, 2],
                    [6, 3, 2, 7, 0, 5, 4, 1],
                    [4, 7, 2, 1, 6, 5, 0, 3],
                    [5, 7, 1, 3, 4, 6, 0, 2],
                    [6, 2, 7, 3, 4, 0, 5, 1],
                    [4, 2, 1, 7, 0, 6, 5, 3],
                    [5, 3, 7, 1, 6, 0, 4, 2],
                    [6, 7, 3, 2, 5, 4, 0, 1],
                    [2, 6, 0, 4, 3, 7, 1, 5],
                    [1, 0, 5, 4, 3, 2, 7, 6],
                    [7, 6, 4, 5, 2, 3, 1, 0],
                    [7, 5, 6, 4, 3, 1, 2, 0],
                    [7, 4, 5, 6, 1, 2, 3, 0],
                    [3, 6, 5, 0, 7, 2, 1, 4]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(1,3), 'size': 3},
                    {'copy': 4, 'cos': Rational(-1,3), 'size': 3},
                    {'copy': 7, 'cos': Rational(-1,1), 'size': 1}
                ],
                'rank': 4,
                'site_node': 'n03',
                'subgroup_node': 'n03',
                'vertex_shape': 'cube',
                'vertices': [
                    [Rational(-1,1), Rational(-1,1), Rational(1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(1,1)],
                    [Rational(-1,1), Rational(1,1), Rational(1,1)],
                    [Rational(-1,1), Rational(-1,1), Rational(-1,1)],
                    [Rational(1,1), Rational(1,1), Rational(1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(1,1), Rational(-1,1)],
                    [Rational(1,1), Rational(1,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 6]], [[1, 2], [4, 1]], [[3, 2]], [[1, 2], [2, 2]], [[2, 3]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5]],
                'copies_per_vertex': 1,
                'cosets': [0, 3, 4, 5, 6, 16],
                'degree': 6,
                'figure': {
                    'kind': 'point',
                    'orbit': 3,
                    'vector': [Rational(0,1), Rational(0,1), Rational(1,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5],
                    [0, 4, 3, 1, 2, 5],
                    [0, 3, 4, 2, 1, 5],
                    [1, 5, 0, 3, 4, 2],
                    [2, 0, 5, 3, 4, 1],
                    [3, 1, 2, 5, 0, 4],
                    [4, 1, 2, 0, 5, 3],
                    [2, 4, 3, 0, 5, 1],
                    [3, 5, 0, 2, 1, 4],
                    [1, 3, 4, 0, 5, 2],
                    [3, 0, 5, 1, 2, 4],
                    [2, 3, 4, 5, 0, 1],
                    [4, 5, 0, 1, 2, 3],
                    [1, 4, 3, 5, 0, 2],
                    [4, 0, 5, 2, 1, 3],
                    [0, 2, 1, 4, 3, 5],
                    [5, 2, 1, 3, 4, 0],
                    [5, 1, 2, 4, 3, 0],
                    [2, 5, 0, 4, 3, 1],
                    [3, 2, 1, 0, 5, 4],
                    [4, 2, 1, 5, 0, 3],
                    [5, 3, 4, 1, 2, 0],
                    [1, 0, 5, 4, 3, 2],
                    [5, 4, 3, 2, 1, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(0,1), 'size': 4},
                    {'copy': 5, 'cos': Rational(-1,1), 'size': 1}
                ],
                'rank': 3,
                'site_node': 'n04',
                'subgroup_node': 'n04',
                'vertex_shape': 'octahedron',
                'vertices': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 6]], [[2, 3]], [[3, 2]], [[1, 6]], [[2, 3]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [
                    [0, 1, 2, 3],
                    [4, 5, 6, 7],
                    [8, 9, 10, 11],
                    [12, 13, 14, 15],
                    [16, 17, 18, 19],
                    [20, 21, 22, 23]
                ],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 3, 5, 7, 8],
                'degree': 6,
                'figure': {
                    'kind': 'polygon',
                    'points': [
                        [Rational(1,1), Rational(2,1), Rational(0,1)],
                        [Rational(-1,1), Rational(-2,1), Rational(0,1)],
                        [Rational(-1,1), Rational(2,1), Rational(0,1)],
                        [Rational(1,1), Rational(-2,1), Rational(0,1)]
                    ],
                    'shape': 'rectangle',
                    'vector': [Rational(1,1), Rational(2,1), Rational(0,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5],
                    [1, 0, 5, 4, 3, 2],
                    [1, 0, 5, 4, 3, 2],
                    [2, 4, 0, 5, 1, 3],
                    [2, 4, 0, 5, 1, 3],
                    [3, 5, 4, 0, 2, 1],
                    [3, 5, 4, 0, 2, 1],
                    [4, 2, 3, 1, 5, 0],
                    [5, 3, 1, 2, 0, 4],
                    [4, 2, 3, 1, 5, 0],
                    [5, 3, 1, 2, 0, 4],
                    [4, 2, 3, 1, 5, 0],
                    [5, 3, 1, 2, 0, 4],
                    [4, 2, 3, 1, 5, 0],
                    [5, 3, 1, 2, 0, 4],
                    [0, 1, 2, 3, 4, 5],
                    [0, 1, 2, 3, 4, 5],
                    [0, 1, 2, 3, 4, 5],
                    [2, 4, 0, 5, 1, 3],
                    [3, 5, 4, 0, 2, 1],
                    [3, 5, 4, 0, 2, 1],
                    [1, 0, 5, 4, 3, 2],
                    [2, 4, 0, 5, 1, 3],
                    [1, 0, 5, 4, 3, 2]
                ],
                'pair_classes': [
                    {'copy': 0, 'shared_vertices': 4, 'size': 1},
                    {'copy': 1, 'shared_vertices': 0, 'size': 1},
                    {'copy': 2, 'shared_vertices': 0, 'size': 1},
                    {'copy': 3, 'shared_vertices': 0, 'size': 1},
                    {'copy': 4, 'shared_vertices': 0, 'size': 1},
                    {'copy': 5, 'shared_vertices': 0, 'size': 1}
                ],
                'rank': 6,
                'site_node': 'n00',
                'subgroup_node': 'n05',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(0,1)],
                    [Rational(-1,1), Rational(-2,1), Rational(0,1)],
                    [Rational(-1,1), Rational(2,1), Rational(0,1)],
                    [Rational(1,1), Rational(-2,1), Rational(0,1)],
                    [Rational(-2,1), Rational(1,1), Rational(0,1)],
                    [Rational(2,1), Rational(-1,1), Rational(0,1)],
                    [Rational(-2,1), Rational(-1,1), Rational(0,1)],
                    [Rational(2,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(2,1), Rational(-1,1)],
                    [Rational(0,1), Rational(-2,1), Rational(1,1)],
                    [Rational(0,1), Rational(2,1), Rational(1,1)],
                    [Rational(0,1), Rational(-2,1), Rational(-1,1)],
                    [Rational(1,1), Rational(0,1), Rational(2,1)],
                    [Rational(-1,1), Rational(0,1), Rational(-2,1)],
                    [Rational(-1,1), Rational(0,1), Rational(2,1)],
                    [Rational(1,1), Rational(0,1), Rational(-2,1)],
                    [Rational(0,1), Rational(1,1), Rational(-2,1)],
                    [Rational(0,1), Rational(-1,1), Rational(2,1)],
                    [Rational(0,1), Rational(-1,1), Rational(-2,1)],
                    [Rational(0,1), Rational(1,1), Rational(2,1)],
                    [Rational(2,1), Rational(0,1), Rational(-1,1)],
                    [Rational(-2,1), Rational(0,1), Rational(1,1)],
                    [Rational(2,1), Rational(0,1), Rational(1,1)],
                    [Rational(-2,1), Rational(0,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 6]], [[2, 1], [4, 1]], [[3, 2]], [[1, 2], [2, 2]], [[1, 2], [2, 2]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9], [10, 11]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 3, 4, 5, 6],
                'degree': 6,
                'figure': {'kind': 'line', 'vector': [Rational(1,1), Rational(-1,1), Rational(0,1)]},
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5],
                    [1, 0, 4, 5, 3, 2],
                    [1, 0, 5, 4, 2, 3],
                    [2, 3, 1, 0, 5, 4],
                    [3, 2, 0, 1, 5, 4],
                    [4, 5, 3, 2, 1, 0],
                    [5, 4, 3, 2, 0, 1],
                    [2, 3, 5, 4, 1, 0],
                    [5, 4, 0, 1, 3, 2],
                    [3, 2, 4, 5, 1, 0],
                    [5, 4, 1, 0, 2, 3],
                    [2, 3, 4, 5, 0, 1],
                    [4, 5, 0, 1, 2, 3],
                    [3, 2, 5, 4, 0, 1],
                    [4, 5, 1, 0, 3, 2],
                    [0, 1, 3, 2, 5, 4],
                    [1, 0, 3, 2, 4, 5],
                    [1, 0, 2, 3, 5, 4],
                    [3, 2, 1, 0, 4, 5],
                    [4, 5, 2, 3, 0, 1],
                    [5, 4, 2, 3, 1, 0],
                    [0, 1, 5, 4, 3, 2],
                    [2, 3, 0, 1, 4, 5],
                    [0, 1, 4, 5, 2, 3]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(0,1), 'size': 1},
                    {'copy': 2, 'cos': Rational(1,2), 'size': 4}
                ],
                'rank': 3,
                'site_node': 'n02',
                'subgroup_node': 'n06',
                'vertex_shape': 'cuboctahedron',
                'vertices': [
                    [Rational(1,1), Rational(-1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(1,1), Rational(0,1)],
                    [Rational(1,1), Rational(1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(-1,1)],
                    [Rational(0,1), Rational(1,1), Rational(1,1)],
                    [Rational(0,1), Rational(-1,1), Rational(1,1)],
                    [Rational(0,1), Rational(1,1), Rational(-1,1)],
                    [Rational(1,1), Rational(0,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(1,1)],
                    [Rational(1,1), Rational(0,1), Rational(1,1)],
                    [Rational(-1,1), Rational(0,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 4]], [[4, 1]], [[1, 1], [3, 1]], [[2, 2]], [[1, 2], [2, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0, 1], [2, 3], [4, 5], [6, 7]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 4],
                'degree': 4,
                'figure': {'kind': 'line', 'vector': [Rational(1,1), Rational(1,1), Rational(-1,1)]},
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3],
                    [1, 3, 0, 2],
                    [2, 0, 3, 1],
                    [1, 2, 3, 0],
                    [3, 0, 1, 2],
                    [3, 2, 0, 1],
                    [2, 3, 1, 0],
                    [0, 2, 3, 1],
                    [0, 3, 1, 2],
                    [3, 1, 0, 2],
                    [2, 1, 3, 0],
                    [1, 3, 2, 0],
                    [3, 0, 2, 1],
                    [2, 0, 1, 3],
                    [1, 2, 0, 3],
                    [3, 2, 1, 0],
                    [2, 3, 0, 1],
                    [1, 0, 3, 2],
                    [2, 1, 0, 3],
                    [1, 0, 2, 3],
                    [0, 1, 3, 2],
                    [0, 2, 1, 3],
                    [0, 3, 2, 1],
                    [3, 1, 2, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(1,3), 'size': 3}
                ],
                'rank': 2,
                'site_node': 'n03',
                'subgroup_node': 'n07',
                'vertex_shape': 'cube',
                'vertices': [
                    [Rational(1,1), Rational(1,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(-1,1), Rational(1,1)],
                    [Rational(-1,1), Rational(1,1), Rational(-1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(1,1), Rational(1,1)],
                    [Rational(1,1), Rational(1,1), Rational(1,1)],
                    [Rational(-1,1), Rational(-1,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 3]], [[1, 1], [2, 1]], [[3, 1]], [[1, 3]], [[1, 1], [2, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0, 1], [2, 3], [4, 5]],
                'copies_per_vertex': 1,
                'cosets': [0, 3, 5],
                'degree': 3,
                'figure': {'kind': 'line', 'vector': [Rational(0,1), Rational(0,1), Rational(1,1)]},
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2],
                    [0, 2, 1],
                    [0, 2, 1],
                    [1, 0, 2],
                    [1, 0, 2],
                    [2, 1, 0],
                    [2, 1, 0],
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
                'site_node': 'n04',
                'subgroup_node': 'n08',
                'vertex_shape': 'octahedron',
                'vertices': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 2]], [[2, 1]], [[1, 2]], [[1, 2]], [[2, 1]]],
                'compound': {'name': 'compound of two tetrahedra', 'uc': 'UC04'},
                'copies': [[0, 1, 2, 3], [4, 5, 6, 7]],
                'copies_per_vertex': 1,
                'cosets': [0, 1],
                'degree': 2,
                'figure': {
                    'kind': 'polyhedron',
                    'points': [
                        [Rational(-1,1), Rational(-1,1), Rational(1,1)],
                        [Rational(1,1), Rational(1,1), Rational(1,1)],
                        [Rational(1,1), Rational(-1,1), Rational(-1,1)],
                        [Rational(-1,1), Rational(1,1), Rational(-1,1)]
                    ],
                    'shape': 'tetrahedron',
                    'vector': [Rational(-1,1), Rational(-1,1), Rational(1,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
                    [1, 0],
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
                    [1, 0]
                ],
                'pair_classes': [
                    {'copy': 0, 'shared_vertices': 4, 'size': 1},
                    {'copy': 1, 'shared_vertices': 0, 'size': 1}
                ],
                'rank': 2,
                'site_node': 'n03',
                'subgroup_node': 'n09',
                'vertex_shape': 'cube',
                'vertices': [
                    [Rational(-1,1), Rational(-1,1), Rational(1,1)],
                    [Rational(1,1), Rational(1,1), Rational(1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(1,1), Rational(-1,1)],
                    [Rational(1,1), Rational(-1,1), Rational(1,1)],
                    [Rational(-1,1), Rational(1,1), Rational(1,1)],
                    [Rational(1,1), Rational(1,1), Rational(-1,1)],
                    [Rational(-1,1), Rational(-1,1), Rational(-1,1)]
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
                [6, 2, 0, 0, 2, 0, 0, 0, 0, 0, 0],
                [6, 6, 0, 0, 0, 6, 0, 0, 0, 0, 0],
                [6, 2, 2, 0, 0, 0, 2, 0, 0, 0, 0],
                [4, 0, 2, 1, 0, 0, 0, 1, 0, 0, 0],
                [3, 3, 1, 0, 1, 3, 1, 0, 1, 0, 0],
                [2, 2, 0, 2, 0, 2, 0, 0, 0, 2, 0],
                [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
            ]
        }
    },
    'schema': 'point-group-atlas/group/1',
    'subduction_basis': {
        'allowed_m': {
            'modulus': 4,
            'residues': [
                {'even': [0], 'irrep': 'A_1', 'irrep_id': 'A1', 'odd': [0]},
                {'even': [2], 'irrep': 'A_2', 'irrep_id': 'A2', 'odd': [2]},
                {'even': [0, 2], 'irrep': 'E', 'irrep_id': 'E', 'odd': [0, 2]},
                {'even': [0, 1, 3], 'irrep': 'T_1', 'irrep_id': 'T1', 'odd': [0, 1, 3]},
                {'even': [1, 2, 3], 'irrep': 'T_2', 'irrep_id': 'T2', 'odd': [1, 2, 3]}
            ]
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
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'display': 'A_{2}',
                    'irrep': 'A_2',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                        },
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
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'display': 'A_{2}',
                    'irrep': 'A_2',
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
                                {'e': Rational(1,1), 'm': -6},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(-11,1), 'm': -2},
                                {'e': Rational(11,1), 'm': 2},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(-1,1), 'm': 6}
                            ],
                            'mu': 1
                        },
                        {
                            'components': [
                                {'e': Rational(-1,1), 'm': -6},
                                {'e': (Rational(-4,1) + Rational(-8,1)*exp(2*pi*I*Rational(1,3))), 'm': -4},
                                {'e': Rational(11,1), 'm': -2},
                                {'e': Rational(-11,1), 'm': 2},
                                {'e': (Rational(4,1) + Rational(8,1)*exp(2*pi*I*Rational(1,3))), 'm': 4},
                                {'e': Rational(1,1), 'm': 6}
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
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'dim': 1,
                    'display': 'A_{2}',
                    'irrep': 'A_2',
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
                    'dim': 2,
                    'display': 'E',
                    'irrep': 'E',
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
                        },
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
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'display': 'T_{1}',
                    'irrep': 'T_1',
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
                    'dim': 3,
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
                    'display': 'T_{2}',
                    'irrep': 'T_2',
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
            'location': 'data/symmetry_adapted_bases/O/',
            'release': 'O_J011-J060.tar',
            'vector_count': 3721
        },
        'generating_function': {
            'denominator': [4, 6],
            'numerators': [
                {'coefficients': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1], 'irrep': 'A_1', 'irrep_id': 'A1'},
                {'coefficients': [0, 0, 0, 1, 0, 0, 1], 'irrep': 'A_2', 'irrep_id': 'A2'},
                {'coefficients': [0, 0, 1, 0, 1, 1, 0, 1], 'irrep': 'E', 'irrep_id': 'E'},
                {'coefficients': [0, 1, 0, 1, 1, 1, 1, 0, 1], 'irrep': 'T_1', 'irrep_id': 'T1'},
                {'coefficients': [0, 0, 1, 1, 1, 1, 1, 1], 'irrep': 'T_2', 'irrep_id': 'T2'}
            ]
        },
        'status': 'enumerated'
    },
    'subduction_embeddings': {
        'alternative_table_count': 3,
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
                'elements': [0, 15],
                'id': 'n01',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 15],
                    'setting': [
                        {'g_class': 'C23', 'g_index': 15, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'}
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
                'transversal': [0, 1, 3, 4, 5, 6, 7, 8, 10, 11, 16, 21]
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
                        {'g_class': 'C26', 'g_index': 18, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': False,
                'normalizer_order': 4,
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
                                'irrep': 'B',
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
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(2,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 3}]}
                                ],
                                'separation': 'unique'
                            },
                            {
                                'N': Rational(2,1),
                                'irrep': 'B',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 3}]}
                                ],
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
                                'N': Rational(2,1),
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(1,1), 'i': 3}]}
                                ],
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
                                'N': Rational(2,1),
                                'irrep': 'B',
                                'kappa': 1,
                                'partners': [
                                    {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 3}]}
                                ],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [{'irrep': 'A', 'multiplicity': 2}, {'irrep': 'B', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 12, 'o3_class': 'C2', 'order': 2, 'schoenflies': 'C_2'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 9, 10, 13, 14, 16]
            },
            {
                'class_size': 4,
                'elements': [0, 7, 8],
                'id': 'n03',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 7, 8],
                    'setting': [
                        {'g_class': 'C3', 'g_index': 7, 'g_symbol': 'C_3', 'h_index': 1, 'h_symbol': 'C_3'}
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
                'transversal': [0, 1, 2, 3, 9, 10, 12, 20]
            },
            {
                'class_size': 3,
                'elements': [0, 1, 2, 15],
                'id': 'n04',
                'monomorphism': {
                    'count': 2,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1, 15, 2],
                    'setting': [
                        {'g_class': 'C4', 'g_index': 1, 'g_symbol': 'C_4', 'h_index': 1, 'h_symbol': 'C_4'}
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
                        'irrep': 'T2',
                        'terms': [
                            {'irrep': 'B', 'multiplicity': 1},
                            {'irrep': '1E1', 'multiplicity': 1},
                            {'irrep': '2E1', 'multiplicity': 1}
                        ]
                    }
                ],
                'subgroup': {'index': 6, 'o3_class': 'C4', 'order': 4, 'schoenflies': 'C_4'},
                'transversal': [0, 3, 4, 5, 6, 16]
            },
            {
                'class_size': 1,
                'elements': [0, 15, 16, 17],
                'id': 'n05',
                'monomorphism': {
                    'count': 6,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 15, 16, 17],
                    'setting': [
                        {'g_class': 'C23', 'g_index': 15, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                        {'g_class': 'C23', 'g_index': 16, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'}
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
                'transversal': [0, 1, 3, 5, 7, 8]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 21, 15, 23],
                        'setting': [
                            {'g_class': 'C26', 'g_index': 21, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                            {'g_class': 'C23', 'g_index': 15, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'}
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
                                'irrep': 'A1',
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
                                'irrep': 'A2',
                                'terms': [{'irrep': 'B3', 'multiplicity': 1}]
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
                                'dim': 2,
                                'irrep': 'E',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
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
                                    },
                                    {
                                        'N': Rational(1,1),
                                        'irrep': 'B3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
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
                                        'irrep': 'A',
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
                                    {'irrep': 'A', 'multiplicity': 1},
                                    {'irrep': 'B1', 'multiplicity': 1},
                                    {'irrep': 'B2', 'multiplicity': 1}
                                ]
                            }
                        ]
                    },
                    {
                        'map': [0, 21, 23, 15],
                        'setting': [
                            {'g_class': 'C26', 'g_index': 21, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                            {'g_class': 'C26', 'g_index': 23, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'}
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
                                'irrep': 'A1',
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
                                'irrep': 'A2',
                                'terms': [{'irrep': 'B2', 'multiplicity': 1}]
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
                                'dim': 2,
                                'irrep': 'E',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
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
                                        'N': Rational(1,1),
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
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
                                        'irrep': 'A',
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
                                        'irrep': 'B3',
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
                                    {'irrep': 'A', 'multiplicity': 1},
                                    {'irrep': 'B1', 'multiplicity': 1},
                                    {'irrep': 'B3', 'multiplicity': 1}
                                ]
                            }
                        ]
                    }
                ],
                'class_size': 3,
                'elements': [0, 15, 21, 23],
                'id': 'n06',
                'monomorphism': {
                    'count': 6,
                    'determined': False,
                    'distinct_subductions': 3,
                    'map': [0, 15, 21, 23],
                    'setting': [
                        {'g_class': 'C23', 'g_index': 15, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                        {'g_class': 'C26', 'g_index': 21, 'g_symbol': 'C_2', 'h_index': 2, 'h_symbol': 'C_2'}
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
                        'dim': 2,
                        'irrep': 'E',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}, {'irrep': 'B1', 'multiplicity': 1}]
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
                                'N': Rational(2,1),
                                'irrep': 'B2',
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
                                'irrep': 'A',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 3}]}],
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
                        'dim': 3,
                        'irrep': 'T2',
                        'terms': [
                            {'irrep': 'A', 'multiplicity': 1},
                            {'irrep': 'B2', 'multiplicity': 1},
                            {'irrep': 'B3', 'multiplicity': 1}
                        ]
                    }
                ],
                'subgroup': {'index': 6, 'o3_class': 'D2', 'order': 4, 'schoenflies': 'D_2'},
                'transversal': [0, 1, 3, 4, 5, 6]
            },
            {
                'class_size': 4,
                'elements': [0, 7, 8, 20, 21, 22],
                'id': 'n07',
                'monomorphism': {
                    'count': 6,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 7, 8, 20, 21, 22],
                    'setting': [
                        {'g_class': 'C3', 'g_index': 7, 'g_symbol': 'C_3', 'h_index': 1, 'h_symbol': 'C_3'},
                        {'g_class': 'C26', 'g_index': 20, 'g_symbol': 'C_2', 'h_index': 3, 'h_symbol': 'C_2'}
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
                'subgroup': {'index': 4, 'o3_class': 'D3', 'order': 6, 'schoenflies': 'D_3'},
                'transversal': [0, 1, 2, 3]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 2, 15, 21, 23, 17, 16],
                        'setting': [
                            {'g_class': 'C4', 'g_index': 1, 'g_symbol': 'C_4', 'h_index': 1, 'h_symbol': 'C_4'},
                            {'g_class': 'C26', 'g_index': 21, 'g_symbol': 'C_2', 'h_index': 4, 'h_symbol': 'C_2'}
                        ],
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
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': 'A2',
                                'terms': [{'irrep': 'B2', 'multiplicity': 1}]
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
                                        'irrep': 'B2',
                                        'kappa': 1,
                                        'partners': [
                                            {'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}, {'e': Rational(-1,1), 'i': 2}]}
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 2,
                                'irrep': 'E',
                                'terms': [{'irrep': 'A1', 'multiplicity': 1}, {'irrep': 'B2', 'multiplicity': 1}]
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
                                                    {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'i': 2}
                                                ]
                                            },
                                            {
                                                'mu': 2,
                                                'terms': [
                                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                                    {'e': Rational(-1,1), 'i': 2}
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
                                        'irrep': 'B1',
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
                                                    {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'i': 1},
                                                    {'e': Rational(1,1), 'i': 2}
                                                ]
                                            }
                                        ],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 3,
                                'irrep': 'T2',
                                'terms': [{'irrep': 'B1', 'multiplicity': 1}, {'irrep': 'E1', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'class_size': 3,
                'elements': [0, 1, 2, 15, 16, 17, 21, 23],
                'id': 'n08',
                'monomorphism': {
                    'count': 8,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 15, 16, 17, 21, 23],
                    'setting': [
                        {'g_class': 'C4', 'g_index': 1, 'g_symbol': 'C_4', 'h_index': 1, 'h_symbol': 'C_4'},
                        {'g_class': 'C23', 'g_index': 16, 'g_symbol': 'C_2', 'h_index': 4, 'h_symbol': 'C_2'}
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
                        'irrep': 'T2',
                        'terms': [{'irrep': 'B2', 'multiplicity': 1}, {'irrep': 'E1', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 3, 'o3_class': 'D4', 'order': 8, 'schoenflies': 'D_4'},
                'transversal': [0, 3, 5]
            },
            {
                'class_size': 1,
                'elements': [0, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
                'id': 'n09',
                'monomorphism': {
                    'count': 24,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 7, 9, 11, 13, 8, 10, 12, 14, 15, 16, 17],
                    'setting': [
                        {'g_class': 'C3', 'g_index': 7, 'g_symbol': 'C_3', 'h_index': 1, 'h_symbol': 'C_3'},
                        {'g_class': 'C3', 'g_index': 9, 'g_symbol': 'C_3', 'h_index': 2, 'h_symbol': 'C_3'}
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
                'transversal': [0, 1]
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
                        {'g_class': 'C4', 'g_index': 1, 'g_symbol': 'C_4', 'h_index': 1, 'h_symbol': 'C_4'},
                        {'g_class': 'C4', 'g_index': 3, 'g_symbol': 'C_4', 'h_index': 3, 'h_symbol': 'C_4'}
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
                'subgroup': {'index': 1, 'o3_class': 'O', 'order': 24, 'schoenflies': 'O'},
                'transversal': [0]
            }
        ],
        'embeddings_with_alternative_settings': 2
    },
    'subduction_o3': {
        'J_max_tabulated': 20,
        'domain': 'integer J',
        'embedding': {'id': 'O/standard'},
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
            }
        },
        'period': 12
    },
    'subduction_unitary': {
        'levels': [
            {
                'bases_location': 'data/subduction_unitary/O/E.json.gz',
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
                'bases_location': 'data/subduction_unitary/O/T1.json.gz',
                'chain': {
                    'image': {
                        'conjugator': [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        'element_map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                        'record': 'data/json/O.json'
                    },
                    'kind': 'U(3) > O(3) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = D^(l,(-1)^l) restricted to the image, pulled back by element_map'
                },
                'dim': 3,
                'irrep': 'T_1',
                'irrep_id': 'T1',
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
                'bases_location': 'data/subduction_unitary/O/T2.json.gz',
                'chain': {
                    'image': {
                        'conjugator': [
                            [Rational(1,1), Rational(0,1), Rational(0,1)],
                            [Rational(0,1), Rational(1,1), Rational(0,1)],
                            [Rational(0,1), Rational(0,1), Rational(1,1)]
                        ],
                        'element_map': [0, 13, 12, 15, 14, 17, 16, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 18, 19, 20, 21, 22, 23],
                        'record': 'data/json/Td.json'
                    },
                    'kind': 'U(3) > O(3) > image',
                    'rule': 'Sym^v = sum over l of r^(v-l) H_l; H_l = D^(l,(-1)^l) restricted to the image, pulled back by element_map'
                },
                'dim': 3,
                'irrep': 'T_2',
                'irrep_id': 'T2',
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
            'o3_classes': 9,
            'o3_classes_by_order': {'1': 1, '12': 1, '2': 1, '24': 1, '3': 1, '4': 2, '6': 1, '8': 1},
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
                    'upper_elements': [0, 15]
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
                    'upper_elements': [0, 7, 8]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n01',
                'upper': 'n04',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 15],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 1, 2, 15]
                }
            },
            {
                'embeddings_in_upper': 3,
                'index': 2,
                'lower': 'n01',
                'upper': 'n05',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 15],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 15, 16, 17]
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
                    'lower_elements': [0, 15],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 15, 21, 23]
                }
            },
            {
                'embeddings_in_upper': 2,
                'index': 2,
                'lower': 'n02',
                'upper': 'n06',
                'witness': {
                    'conjugator': 6,
                    'conjugator_symbol': 'C_4^3',
                    'lower_elements': [0, 21],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 15, 21, 23]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n02',
                'upper': 'n07',
                'witness': {
                    'conjugator': 2,
                    'conjugator_symbol': 'C_4^3',
                    'lower_elements': [0, 20],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 7, 8, 20, 21, 22]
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
                    'lower_elements': [0, 7, 8],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_3', 'C_3^2'],
                    'upper_elements': [0, 7, 8, 20, 21, 22]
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
                    'lower_elements': [0, 7, 8],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_3', 'C_3^2'],
                    'upper_elements': [0, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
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
                    'lower_elements': [0, 1, 2, 15],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_4', 'C_4^3', 'C_2'],
                    'upper_elements': [0, 1, 2, 15, 16, 17, 21, 23]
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
                    'lower_elements': [0, 15, 16, 17],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2', 'C_2', 'C_2'],
                    'upper_elements': [0, 1, 2, 15, 16, 17, 21, 23]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 3,
                'lower': 'n05',
                'upper': 'n09',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 15, 16, 17],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2', 'C_2', 'C_2'],
                    'upper_elements': [0, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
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
                    'lower_elements': [0, 15, 21, 23],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2', 'C_2', 'C_2'],
                    'upper_elements': [0, 1, 2, 15, 16, 17, 21, 23]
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
                    'lower_elements': [0, 7, 8, 20, 21, 22],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_3', 'C_3^2', 'C_2', 'C_2', 'C_2'],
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
                    'lower_elements': [0, 1, 2, 15, 16, 17, 21, 23],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_4', 'C_4^3', 'C_2', 'C_2', 'C_2', 'C_2', 'C_2'],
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
                    'lower_elements': [0, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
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
                'centralizer': {'elements': [0, 1, 2, 15, 16, 17, 21, 23], 'node': 'n08'},
                'class_size': 3,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 15]},
                        {'conjugator': 5, 'conjugator_symbol': 'C_4', 'elements': [0, 16]},
                        {'conjugator': 3, 'conjugator_symbol': 'C_4', 'elements': [0, 17]}
                    ],
                    'representative': {
                        'class_ids': ['C23', 'E'],
                        'elements': [0, 15],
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
                'normalizer': {'elements': [0, 1, 2, 15, 16, 17, 21, 23], 'node': 'n08'},
                'normalizer_order': 8,
                'o3_class': 'C2',
                'o3_schoenflies': 'C_2',
                'order': 2
            },
            {
                'centralizer': {'elements': [0, 16, 18, 22], 'node': 'n06'},
                'class_size': 6,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 18]},
                        {'conjugator': 1, 'conjugator_symbol': 'C_4', 'elements': [0, 19]},
                        {'conjugator': 2, 'conjugator_symbol': 'C_4^3', 'elements': [0, 20]},
                        {'conjugator': 6, 'conjugator_symbol': 'C_4^3', 'elements': [0, 21]},
                        {'conjugator': 3, 'conjugator_symbol': 'C_4', 'elements': [0, 22]},
                        {'conjugator': 5, 'conjugator_symbol': 'C_4', 'elements': [0, 23]}
                    ],
                    'representative': {
                        'class_ids': ['C26', 'E'],
                        'elements': [0, 18],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(-1,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_2']
                    }
                },
                'id': 'n02',
                'index': 12,
                'normal': False,
                'normalizer': {'elements': [0, 16, 18, 22], 'node': 'n06'},
                'normalizer_order': 4,
                'o3_class': 'C2',
                'o3_schoenflies': 'C_2',
                'order': 2
            },
            {
                'centralizer': {'elements': [0, 7, 8], 'node': 'n03'},
                'class_size': 4,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 7, 8]},
                        {'conjugator': 1, 'conjugator_symbol': 'C_4', 'elements': [0, 9, 10]},
                        {'conjugator': 2, 'conjugator_symbol': 'C_4^3', 'elements': [0, 11, 12]},
                        {'conjugator': 4, 'conjugator_symbol': 'C_4^3', 'elements': [0, 13, 14]}
                    ],
                    'representative': {
                        'class_ids': ['C3', 'E'],
                        'elements': [0, 7, 8],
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
                'normalizer': {'elements': [0, 7, 8, 20, 21, 22], 'node': 'n07'},
                'normalizer_order': 6,
                'o3_class': 'C3',
                'o3_schoenflies': 'C_3',
                'order': 3
            },
            {
                'centralizer': {'elements': [0, 1, 2, 15], 'node': 'n04'},
                'class_size': 3,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 2, 15]},
                        {'conjugator': 5, 'conjugator_symbol': 'C_4', 'elements': [0, 3, 4, 16]},
                        {'conjugator': 3, 'conjugator_symbol': 'C_4', 'elements': [0, 5, 6, 17]}
                    ],
                    'representative': {
                        'class_ids': ['C23', 'C4', 'E'],
                        'elements': [0, 1, 2, 15],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_4', 'C_4^3', 'C_2']
                    }
                },
                'id': 'n04',
                'index': 6,
                'normal': False,
                'normalizer': {'elements': [0, 1, 2, 15, 16, 17, 21, 23], 'node': 'n08'},
                'normalizer_order': 8,
                'o3_class': 'C4',
                'o3_schoenflies': 'C_4',
                'order': 4
            },
            {
                'centralizer': {'elements': [0, 15, 16, 17], 'node': 'n05'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 15, 16, 17]}],
                    'representative': {
                        'class_ids': ['C23', 'E'],
                        'elements': [0, 15, 16, 17],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_2', 'C_2', 'C_2']
                    }
                },
                'id': 'n05',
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
                'centralizer': {'elements': [0, 15, 21, 23], 'node': 'n06'},
                'class_size': 3,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 15, 21, 23]},
                        {'conjugator': 5, 'conjugator_symbol': 'C_4', 'elements': [0, 16, 18, 22]},
                        {'conjugator': 3, 'conjugator_symbol': 'C_4', 'elements': [0, 17, 19, 20]}
                    ],
                    'representative': {
                        'class_ids': ['C23', 'C26', 'E'],
                        'elements': [0, 15, 21, 23],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_2', 'C_2', 'C_2']
                    }
                },
                'id': 'n06',
                'index': 6,
                'normal': False,
                'normalizer': {'elements': [0, 1, 2, 15, 16, 17, 21, 23], 'node': 'n08'},
                'normalizer_order': 8,
                'o3_class': 'D2',
                'o3_schoenflies': 'D_2',
                'order': 4
            },
            {
                'centralizer': {'elements': [0], 'node': 'n00'},
                'class_size': 4,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 7, 8, 20, 21, 22]},
                        {'conjugator': 1, 'conjugator_symbol': 'C_4', 'elements': [0, 9, 10, 18, 20, 23]},
                        {
                            'conjugator': 2,
                            'conjugator_symbol': 'C_4^3',
                            'elements': [0, 11, 12, 19, 22, 23]
                        },
                        {
                            'conjugator': 4,
                            'conjugator_symbol': 'C_4^3',
                            'elements': [0, 13, 14, 18, 19, 21]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C26', 'C3', 'E'],
                        'elements': [0, 7, 8, 20, 21, 22],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(-1,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_3', 'C_3^2', 'C_2', 'C_2', 'C_2']
                    }
                },
                'id': 'n07',
                'index': 4,
                'normal': False,
                'normalizer': {'elements': [0, 7, 8, 20, 21, 22], 'node': 'n07'},
                'normalizer_order': 6,
                'o3_class': 'D3',
                'o3_schoenflies': 'D_3',
                'order': 6
            },
            {
                'centralizer': {'elements': [0, 15], 'node': 'n01'},
                'class_size': 3,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 15, 16, 17, 21, 23]
                        },
                        {
                            'conjugator': 5,
                            'conjugator_symbol': 'C_4',
                            'elements': [0, 3, 4, 15, 16, 17, 18, 22]
                        },
                        {
                            'conjugator': 3,
                            'conjugator_symbol': 'C_4',
                            'elements': [0, 5, 6, 15, 16, 17, 19, 20]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C23', 'C26', 'C4', 'E'],
                        'elements': [0, 1, 2, 15, 16, 17, 21, 23],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_4', 'C_4^3', 'C_2', 'C_2', 'C_2', 'C_2', 'C_2']
                    }
                },
                'id': 'n08',
                'index': 3,
                'normal': False,
                'normalizer': {'elements': [0, 1, 2, 15, 16, 17, 21, 23], 'node': 'n08'},
                'normalizer_order': 8,
                'o3_class': 'D4',
                'o3_schoenflies': 'D_4',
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
                            'elements': [0, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C23', 'C3', 'E'],
                        'elements': [0, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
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
                        'class_ids': ['C23', 'C26', 'C3', 'C4', 'E'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(2,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(2,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(2,1), Rational(0,1), Rational(0,1)], 'kind': 'axis'},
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
                            {'cartesian': [Rational(-1,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(-1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(1,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(-1,1), Rational(0,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(1,1), Rational(1,1), Rational(0,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'C_4',
                            'C_4^3',
                            'C_4',
                            'C_4^3',
                            'C_4',
                            'C_4^3',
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
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2',
                            'C_2'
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
                'o3_class': 'O',
                'o3_schoenflies': 'O',
                'order': 24
            }
        ]
    },
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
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
                'polar': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 1, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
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
                'polar': {'denominator': [2, 4, 6], 'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 1]}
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
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 12, '2,1': 6, '2,2': 15, '3,1': 12},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 12, '2,1': 6, '2,2': 15, '3,1': 12},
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
                'polar': {'denominator': [1, 2, 4], 'numerator': [1, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 12, '2,1': 6, '2,2': 15, '3,1': 12},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 12, '2,1': 6, '2,2': 15, '3,1': 12},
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
                'polar': {'denominator': [1, 2, 4], 'numerator': [1, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 12, '2,1': 6, '2,2': 15, '3,1': 12},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 4, '1,2': 6, '1,3': 12, '2,1': 6, '2,2': 15, '3,1': 12},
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
                'polar': {'denominator': [1, 2, 4], 'numerator': [1, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 10, '1,2': 18, '1,3': 32, '2,1': 18, '2,2': 39, '3,1': 32},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 10, '1,2': 18, '1,3': 32, '2,1': 18, '2,2': 39, '3,1': 32},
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
                'polar': {'denominator': [1, 2, 12], 'numerator': [2, 1, 2, 2, 3, 1, 3, 1, 3, 2, 2, 1, 2]}
            }
        }
    ]
}
