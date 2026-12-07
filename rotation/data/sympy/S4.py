# S4 (S_4): data/json/S4.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3t = {
    'cartesian_tensors': {
        'functions': [
            {
                'J': 0,
                'irreps': ['A'],
                'kind': 'polar',
                'name': 's',
                'poly': {'0,0,0': Rational(1,1)},
                'set': 's',
                'single_irrep': True,
                'space': 'polar-0'
            },
            {
                'J': 1,
                'irreps': ['1E1', '2E1'],
                'kind': 'polar',
                'name': 'p_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': False,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['1E1', '2E1'],
                'kind': 'polar',
                'name': 'p_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': False,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['B'],
                'kind': 'polar',
                'name': 'p_z',
                'poly': {'0,0,1': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 2,
                'irreps': ['A'],
                'kind': 'polar',
                'name': 'd_z2',
                'poly': {'0,0,2': Rational(2,1), '0,2,0': Rational(-1,1), '2,0,0': Rational(-1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['B'],
                'kind': 'polar',
                'name': 'd_x2-y2',
                'poly': {'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['B'],
                'kind': 'polar',
                'name': 'd_xy',
                'poly': {'1,1,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['1E1', '2E1'],
                'kind': 'polar',
                'name': 'd_yz',
                'poly': {'0,1,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['1E1', '2E1'],
                'kind': 'polar',
                'name': 'd_zx',
                'poly': {'1,0,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 3,
                'irreps': ['B'],
                'kind': 'polar',
                'name': 'f_z3',
                'poly': {'0,0,3': Rational(2,1), '0,2,1': Rational(-3,1), '2,0,1': Rational(-3,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E1', '2E1'],
                'kind': 'polar',
                'name': 'f_xz2',
                'poly': {'1,0,2': Rational(4,1), '1,2,0': Rational(-1,1), '3,0,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E1', '2E1'],
                'kind': 'polar',
                'name': 'f_yz2',
                'poly': {'0,1,2': Rational(4,1), '0,3,0': Rational(-1,1), '2,1,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['A'],
                'kind': 'polar',
                'name': 'f_z(x2-y2)',
                'poly': {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['A'],
                'kind': 'polar',
                'name': 'f_xyz',
                'poly': {'1,1,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E1', '2E1'],
                'kind': 'polar',
                'name': 'f_x(x2-3y2)',
                'poly': {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E1', '2E1'],
                'kind': 'polar',
                'name': 'f_y(3x2-y2)',
                'poly': {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 1,
                'irreps': ['1E1', '2E1'],
                'kind': 'axial',
                'name': 'R_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': False,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['1E1', '2E1'],
                'kind': 'axial',
                'name': 'R_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': False,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['A'],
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
                        'irrep': 'A',
                        'multiplicity': 1
                    }
                ],
                'dim': 1,
                'harmonic_dim': 1,
                'id': 'polar-0',
                'kind': 'polar',
                'multiplicities': {'A': 1},
                'rank': 0
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'B',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'polar-1',
                'kind': 'polar',
                'multiplicities': {'1E1': 1, '2E1': 1, 'B': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}, {'0,0,2': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)}, {'1,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'B',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,1,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'polar-2',
                'kind': 'polar',
                'multiplicities': {'1E1': 1, '2E1': 1, 'A': 2, 'B': 2},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)}, {'1,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)}, {'0,0,3': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'B',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'0,3,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '3,0,0': Rational(1,1)},
                            {'1,2,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '2,1,0': Rational(1,1)},
                            {'0,1,2': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,2': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'0,3,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '3,0,0': Rational(1,1)},
                            {'1,2,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '2,1,0': Rational(1,1)},
                            {'0,1,2': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,2': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 3
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'polar-3',
                'kind': 'polar',
                'multiplicities': {'1E1': 3, '2E1': 3, 'A': 2, 'B': 2},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'0,4,0': Rational(1,1), '4,0,0': Rational(1,1)},
                            {'1,3,0': Rational(-1,1), '3,1,0': Rational(1,1)},
                            {'2,2,0': Rational(1,1)},
                            {'0,2,2': Rational(1,1), '2,0,2': Rational(1,1)},
                            {'0,0,4': Rational(1,1)}
                        ],
                        'dim': 5,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 5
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
                        'irrep': 'B',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {'0,3,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '3,0,1': Rational(1,1)},
                            {'1,2,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '2,1,1': Rational(1,1)},
                            {'0,1,3': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,3': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'0,3,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '3,0,1': Rational(1,1)},
                            {'1,2,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '2,1,1': Rational(1,1)},
                            {'0,1,3': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,3': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 3
                    }
                ],
                'dim': 15,
                'harmonic_dim': 9,
                'id': 'polar-4',
                'kind': 'polar',
                'multiplicities': {'1E1': 3, '2E1': 3, 'A': 5, 'B': 4},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'axial-1',
                'kind': 'axial',
                'multiplicities': {'1E1': 1, '2E1': 1, 'A': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)}, {'1,1,0': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}, {'0,0,2': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'B',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,1,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'axial-2',
                'kind': 'axial',
                'multiplicities': {'1E1': 1, '2E1': 1, 'A': 2, 'B': 2},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)}, {'0,0,3': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 2
                    },
                    {
                        'basis': [{'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)}, {'1,1,1': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'B',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {'0,3,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '3,0,0': Rational(1,1)},
                            {'1,2,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '2,1,0': Rational(1,1)},
                            {'0,1,2': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,2': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {'0,3,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '3,0,0': Rational(1,1)},
                            {'1,2,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '2,1,0': Rational(1,1)},
                            {'0,1,2': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,2': Rational(1,1)}
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 3
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'axial-3',
                'kind': 'axial',
                'multiplicities': {'1E1': 3, '2E1': 3, 'A': 2, 'B': 2},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': Rational(1,1)},
                            {'12': Rational(1,1)},
                            {'13': Rational(1,1), '23': Rational(1,1)},
                            {'16': Rational(1,1), '26': Rational(-1,1)},
                            {'33': Rational(1,1)},
                            {'44': Rational(1,1), '55': Rational(1,1)},
                            {'66': Rational(1,1)}
                        ],
                        'dim': 7,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 7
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
                        'irrep': 'B',
                        'multiplicity': 6
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '25': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'15': Rational(1,1), '24': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'34': Rational(1,1), '35': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'46': Rational(1,1), '56': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 4,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '25': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'15': Rational(1,1), '24': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'34': Rational(1,1), '35': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'46': Rational(1,1), '56': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 4,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 4
                    }
                ],
                'dim': 21,
                'id': 'elastic',
                'kind': 'polar',
                'multiplicities': {'1E1': 4, '2E1': 4, 'A': 7, 'B': 6},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'14': Rational(1,1), '25': Rational(1,1)},
                            {'15': Rational(1,1), '24': Rational(-1,1)},
                            {'31': Rational(1,1), '32': Rational(-1,1)},
                            {'36': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '25': Rational(-1,1)},
                            {'15': Rational(1,1), '24': Rational(1,1)},
                            {'31': Rational(1,1), '32': Rational(1,1)},
                            {'33': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'B',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'12': Rational(1,1), '21': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'13': Rational(1,1), '23': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'16': Rational(1,1), '26': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'34': Rational(1,1), '35': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 5,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'12': Rational(1,1), '21': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'13': Rational(1,1), '23': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'16': Rational(1,1), '26': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'34': Rational(1,1), '35': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 5,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 5
                    }
                ],
                'dim': 18,
                'id': 'piezoelectric',
                'kind': 'polar',
                'multiplicities': {'1E1': 5, '2E1': 5, 'A': 4, 'B': 4},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'13': Rational(1,1), '23': Rational(1,1)},
                            {'33': Rational(1,1)},
                            {'41': Rational(1,1), '52': Rational(-1,1)},
                            {'42': Rational(1,1), '51': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'A',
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
                        'irrep': 'B',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'12': Rational(1,1), '21': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'31': Rational(1,1), '32': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'43': Rational(1,1), '53': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'61': Rational(1,1), '62': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 5,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'12': Rational(1,1), '21': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'31': Rational(1,1), '32': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'43': Rational(1,1), '53': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'61': Rational(1,1), '62': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 5,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 5
                    }
                ],
                'dim': 18,
                'id': 'electrogyration',
                'kind': 'axial',
                'multiplicities': {'1E1': 5, '2E1': 5, 'A': 4, 'B': 4},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'11': Rational(1,1), '22': Rational(1,1)},
                            {'12': Rational(1,1), '21': Rational(1,1)},
                            {'13': Rational(1,1), '23': Rational(1,1)},
                            {'16': Rational(1,1), '26': Rational(-1,1)},
                            {'31': Rational(1,1), '32': Rational(1,1)},
                            {'33': Rational(1,1)},
                            {'44': Rational(1,1), '55': Rational(1,1)},
                            {'45': Rational(1,1), '54': Rational(-1,1)},
                            {'61': Rational(1,1), '62': Rational(-1,1)},
                            {'66': Rational(1,1)}
                        ],
                        'dim': 10,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 10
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
                        'irrep': 'B',
                        'multiplicity': 10
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '25': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'15': Rational(1,1), '24': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'34': Rational(1,1), '35': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'41': Rational(1,1), '52': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'42': Rational(1,1), '51': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'43': Rational(1,1), '53': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'46': Rational(1,1), '56': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'64': Rational(1,1), '65': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 8,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 8
                    },
                    {
                        'basis': [
                            {'14': Rational(1,1), '25': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'15': Rational(1,1), '24': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'34': Rational(1,1), '35': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'41': Rational(1,1), '52': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'42': Rational(1,1), '51': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'43': Rational(1,1), '53': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'46': Rational(1,1), '56': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'64': Rational(1,1), '65': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 8,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 8
                    }
                ],
                'dim': 36,
                'id': 'photoelastic',
                'kind': 'polar',
                'multiplicities': {'1E1': 8, '2E1': 8, 'A': 10, 'B': 10},
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'1111': Rational(1,1), '2222': Rational(1,1)},
                            {'1112': Rational(1,1), '2122': Rational(-1,1)},
                            {'1122': Rational(1,1), '2112': Rational(1,1)},
                            {'1133': Rational(1,1), '2233': Rational(1,1)},
                            {'1222': Rational(1,1), '2111': Rational(-1,1)},
                            {'1233': Rational(1,1), '2133': Rational(-1,1)},
                            {'3113': Rational(1,1), '3223': Rational(1,1)},
                            {'3333': Rational(1,1)}
                        ],
                        'dim': 8,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 8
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
                        'irrep': 'B',
                        'multiplicity': 8
                    },
                    {
                        'basis': [
                            {'1113': Rational(1,1), '2223': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'1123': Rational(1,1), '2123': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'1223': Rational(1,1), '2113': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'1333': Rational(1,1), '2333': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'3111': Rational(1,1), '3222': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'3112': Rational(1,1), '3122': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'3133': Rational(1,1), '3233': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 7,
                        'field': 'Q(zeta)',
                        'irrep': '1E1',
                        'multiplicity': 7
                    },
                    {
                        'basis': [
                            {'1113': Rational(1,1), '2223': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'1123': Rational(1,1), '2123': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'1223': Rational(1,1), '2113': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'1333': Rational(1,1), '2333': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'3111': Rational(1,1), '3222': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'3112': Rational(1,1), '3122': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'3133': Rational(1,1), '3233': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 7,
                        'field': 'Q(zeta)',
                        'irrep': '2E1',
                        'multiplicity': 7
                    }
                ],
                'dim': 30,
                'id': 'third-harmonic',
                'kind': 'polar',
                'multiplicities': {'1E1': 7, '2E1': 7, 'A': 8, 'B': 8},
                'rank': 4
            },
            {
                'dim': 81,
                'id': 'general-4',
                'kind': 'polar',
                'multiplicities': {'1E1': 20, '2E1': 20, 'A': 21, 'B': 20},
                'rank': 4
            }
        ]
    },
    'character_table': {
        'class_count': 4,
        'classes': [
            {
                'ambivalent': True,
                'angle': [0, 1],
                'axis_order_n': 1,
                'axis_type': 'identity',
                'centralizer_order': 4,
                'det': 1,
                'display': 'E',
                'element_order': 1,
                'id': 'E',
                'inverse_class': 'E',
                'label': 'E',
                'pole': {'kind': 'none'},
                'power_map': 'E',
                'power_maps': {'2': 'E'},
                'size': 1
            },
            {
                'ambivalent': True,
                'angle': [1, 2],
                'axis_order_n': 2,
                'axis_type': 'principal',
                'centralizer_order': 4,
                'det': 1,
                'display': 'C_{2}',
                'element_order': 2,
                'id': 'C2',
                'inverse_class': 'C2',
                'label': 'C_2',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'E',
                'power_maps': {'2': 'E'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [1, 4],
                'axis_order_n': 4,
                'axis_type': 'principal',
                'centralizer_order': 4,
                'det': -1,
                'display': 'S_{4}',
                'element_order': 4,
                'id': 'S4',
                'inverse_class': 'S43',
                'label': 'S_4',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C2',
                'power_maps': {'2': 'C2'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [3, 4],
                'axis_order_n': 4,
                'axis_type': 'principal',
                'centralizer_order': 4,
                'det': -1,
                'display': 'S_{4}^{3}',
                'element_order': 4,
                'id': 'S43',
                'inverse_class': 'S4',
                'label': 'S_4^3',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C2',
                'power_maps': {'2': 'C2'},
                'size': 1
            }
        ],
        'irreps': [
            {
                'bethe': 'Gamma_1',
                'bilbao': 'Gamma_1',
                'chi': [Rational(1,1), Rational(1,1), Rational(1,1), Rational(1,1)],
                'conjugate_of': None,
                'dim': 1,
                'display': 'A',
                'frobenius_schur': 1,
                'id': 'A',
                'image': 'C_1',
                'kernel': 'n02',
                'label': 'A',
                'matrices': {
                    'by_element': [[[Rational(1,1)]], [[Rational(1,1)]], [[Rational(1,1)]], [[Rational(1,1)]]],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': 'A',
                'pair_label': None
            },
            {
                'bethe': 'Gamma_2',
                'bilbao': 'Gamma_2',
                'chi': [Rational(1,1), Rational(1,1), Rational(-1,1), Rational(-1,1)],
                'conjugate_of': None,
                'dim': 1,
                'display': 'B',
                'frobenius_schur': 1,
                'id': 'B',
                'image': 'C_2',
                'kernel': 'n01',
                'label': 'B',
                'matrices': {
                    'by_element': [[[Rational(1,1)]], [[Rational(1,1)]], [[Rational(-1,1)]], [[Rational(-1,1)]]],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': 'B',
                'pair_label': None
            },
            {
                'bethe': 'Gamma_4',
                'bilbao': 'Gamma_4',
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': '2E1',
                'dim': 1,
                'display': '{}^{1}E',
                'frobenius_schur': 0,
                'id': '1E1',
                'image': 'C_4',
                'kernel': 'n00',
                'label': '1E',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': '1E_1',
                'pair_label': 'E'
            },
            {
                'bethe': 'Gamma_3',
                'bilbao': 'Gamma_3',
                'chi': [
                    Rational(1,1),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                ],
                'conjugate_of': '1E1',
                'dim': 1,
                'display': '{}^{2}E',
                'frobenius_schur': 0,
                'id': '2E1',
                'image': 'C_4',
                'kernel': 'n00',
                'label': '2E',
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,4)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,4)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': '2E_1',
                'pair_label': 'E'
            }
        ]
    },
    'clebsch_gordan': {
        'irreps': ['A', 'B', '1E1', '2E1'],
        'kind': 'table',
        'products': [
            {
                'a': 'A',
                'b': 'A',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': 'B',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'B',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '1E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'A',
                'b': '2E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': 'B',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '1E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'B',
                'b': '2E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '1E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'B',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1',
                'b': '2E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'A',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1',
                'b': '2E1',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'B',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'elements': {
        'count': 4,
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
                'angle': [1, 2],
                'class_id': 'C2',
                'class_label': 'C_2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 2]}},
                'index': 1,
                'inverse': 1,
                'matrix': [
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_2', 'root': 'C_2', 'sense': None},
                'order': 2,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_2'
            },
            {
                'angle': [1, 4],
                'class_id': 'S4',
                'class_label': 'S_4',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-1, 4]}},
                'index': 2,
                'inverse': 3,
                'matrix': [
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(-1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'S_4^+', 'root': 'S_4', 'sense': '+'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'S_4'
            },
            {
                'angle': [3, 4],
                'class_id': 'S43',
                'class_label': 'S_4^3',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 4]}},
                'index': 3,
                'inverse': 2,
                'matrix': [
                    [Rational(0,1), Rational(-1,1), Rational(0,1)],
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'S_4^3-', 'root': 'S_4^3', 'sense': '-'},
                'order': 4,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'S_4^3'
            }
        ],
        'multiplication_table': [[0, 1, 2, 3], [1, 0, 3, 2], [2, 3, 1, 0], [3, 2, 0, 1]]
    },
    'fundamental_domain': {
        'cell': {
            'facets': [
                {
                    'angle': [1, 2],
                    'distance': Rational(1,1),
                    'element': 1,
                    'inverse': 1,
                    'unit_axis': [Rational(0,1), Rational(0,1), Rational(1,1)]
                }
            ],
            'shape': 'slab',
            'vertices': []
        },
        'components': ['proper'],
        'harmonics': {
            'blocks': 'rotation/S4#/subduction_basis',
            'count': [
                {'J': 0, 'harmonics': 1, 'invariants': 1, 'p': 1},
                {'J': 0, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 1, 'harmonics': 3, 'invariants': 1, 'p': 1},
                {'J': 1, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 2, 'harmonics': 5, 'invariants': 1, 'p': 1},
                {'J': 2, 'harmonics': 10, 'invariants': 2, 'p': -1},
                {'J': 3, 'harmonics': 7, 'invariants': 1, 'p': 1},
                {'J': 3, 'harmonics': 14, 'invariants': 2, 'p': -1},
                {'J': 4, 'harmonics': 27, 'invariants': 3, 'p': 1},
                {'J': 4, 'harmonics': 18, 'invariants': 2, 'p': -1},
                {'J': 5, 'harmonics': 33, 'invariants': 3, 'p': 1},
                {'J': 5, 'harmonics': 22, 'invariants': 2, 'p': -1},
                {'J': 6, 'harmonics': 39, 'invariants': 3, 'p': 1},
                {'J': 6, 'harmonics': 52, 'invariants': 4, 'p': -1},
                {'J': 7, 'harmonics': 45, 'invariants': 3, 'p': 1},
                {'J': 7, 'harmonics': 60, 'invariants': 4, 'p': -1},
                {'J': 8, 'harmonics': 85, 'invariants': 5, 'p': 1},
                {'J': 8, 'harmonics': 68, 'invariants': 4, 'p': -1},
                {'J': 9, 'harmonics': 95, 'invariants': 5, 'p': 1},
                {'J': 9, 'harmonics': 76, 'invariants': 4, 'p': -1},
                {'J': 10, 'harmonics': 105, 'invariants': 5, 'p': 1},
                {'J': 10, 'harmonics': 126, 'invariants': 6, 'p': -1}
            ],
            'determinant': 'B',
            'euler': 'rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler',
            'generating_function': {
                'denominator': [2, 2, 4, 4],
                'numerators': [
                    {
                        'coefficients': [1, 0, 3, 14, 16, -6, -16, 2, -1, -10, -3],
                        'irrep_id': 'A',
                        'parity': '(-1)^J'
                    },
                    {
                        'coefficients': [0, 3, 10, 1, -2, 16, 6, -16, -14, -3, 0, -1],
                        'irrep_id': 'B',
                        'parity': '-(-1)^J'
                    }
                ]
            },
            'norm': {
                'divisor': {'coefficient': 2, 'constant': 1, 'index_symbol': 'J'},
                'rule': 'the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)',
                'volume': 'rotation/S4#/fundamental_domain/volumes/domain'
            },
            'rule': "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
            'trivial': 'A'
        },
        'space': {'lens': [4, 1], 'name': 'lens space'},
        'volumes': {
            'cell': {'coefficient': [4, 1], 'dimension': 3, 'pi_power': 2},
            'domain': {'coefficient': [4, 1], 'dimension': 3, 'pi_power': 2},
            'group': {'coefficient': [4, 1], 'dimension': 0, 'pi_power': 0},
            'o3': {'coefficient': [16, 1], 'dimension': 3, 'pi_power': 2}
        }
    },
    'fusion': {
        'identity': 'A',
        'irreps': ['A', 'B', '1E1', '2E1'],
        'kind': 'table',
        'n_irreps': 4,
        'products': [
            {
                'a': 'A',
                'antisymmetric': [],
                'b': 'A',
                'diagonal': True,
                'display': 'A',
                'symmetric': [{'irrep': 'A', 'mult': 1}],
                'terms': [{'irrep': 'A', 'mult': 1}]
            },
            {
                'a': 'A',
                'b': 'B',
                'diagonal': False,
                'display': 'B',
                'terms': [{'irrep': 'B', 'mult': 1}]
            },
            {
                'a': 'A',
                'b': '1E1',
                'diagonal': False,
                'display': '1E',
                'terms': [{'irrep': '1E1', 'mult': 1}]
            },
            {
                'a': 'A',
                'b': '2E1',
                'diagonal': False,
                'display': '2E',
                'terms': [{'irrep': '2E1', 'mult': 1}]
            },
            {
                'a': 'B',
                'antisymmetric': [],
                'b': 'B',
                'diagonal': True,
                'display': 'A',
                'symmetric': [{'irrep': 'A', 'mult': 1}],
                'terms': [{'irrep': 'A', 'mult': 1}]
            },
            {
                'a': 'B',
                'b': '1E1',
                'diagonal': False,
                'display': '2E',
                'terms': [{'irrep': '2E1', 'mult': 1}]
            },
            {
                'a': 'B',
                'b': '2E1',
                'diagonal': False,
                'display': '1E',
                'terms': [{'irrep': '1E1', 'mult': 1}]
            },
            {
                'a': '1E1',
                'antisymmetric': [],
                'b': '1E1',
                'diagonal': True,
                'display': 'B',
                'symmetric': [{'irrep': 'B', 'mult': 1}],
                'terms': [{'irrep': 'B', 'mult': 1}]
            },
            {
                'a': '1E1',
                'b': '2E1',
                'diagonal': False,
                'display': 'A',
                'terms': [{'irrep': 'A', 'mult': 1}]
            },
            {
                'a': '2E1',
                'antisymmetric': [],
                'b': '2E1',
                'diagonal': True,
                'display': 'B',
                'symmetric': [{'irrep': 'B', 'mult': 1}],
                'terms': [{'irrep': 'B', 'mult': 1}]
            }
        ]
    },
    'group': {
        'abstract_type': 'Z_4',
        'allowed_properties': [
            {
                'jahn': 'eV',
                'properties': [
                    'ferroaxial order',
                    'the antisymmetric parts of the Seebeck and Peltier tensors'
                ],
                'spaces': ['axial-1']
            },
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
                'jahn': '[V3]',
                'properties': ['the real part of the second-order susceptibility without dispersion'],
                'spaces': ['polar-3']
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
            },
            {
                'jahn': 'e[V3]',
                'properties': [
                    'the imaginary part of the second-order susceptibility of a magnetic dipole without dispersion'
                ],
                'spaces': ['axial-3']
            }
        ],
        'alternative_names': [],
        'altmann_T': 13,
        'automorphisms': {
            'class_orbits': [['E'], ['C2'], ['S4', 'S43']],
            'induced_class_orbits': [['E'], ['C2'], ['S4', 'S43']],
            'induced_irrep_orbits': [['A'], ['B'], ['1E1', '2E1']],
            'induced_order': 2,
            'inner_order': 1,
            'irrep_orbits': [['A'], ['B'], ['1E1', '2E1']],
            'order': 2,
            'outer_order': 2
        },
        'center': {'index': 1, 'node': 'n02', 'o3_class': 'S4', 'order': 4, 'schoenflies': 'S_4'},
        'centralizer': {'normalizer_index': 2, 'schoenflies': 'C_infh'},
        'commutator_subgroup': {'index': 4, 'node': 'n00', 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'},
        'contains_inversion': False,
        'contains_sigma_h': False,
        'conway_smith': 'CC(4)',
        'crystal_family': 'tetragonal',
        'crystal_system': 'tetragonal',
        'crystallographic': True,
        'determinant_character': 'B',
        'family': {'N': 2, 'name': 'S2n'},
        'gap_smallgroup_id': [4, 1],
        'hermann_mauguin': '-4',
        'hk': {'H': 'C_4', 'K': 'C_2'},
        'ihrig_golubitsky': 'Z_4^-',
        'lattices': [{'bravais': 'tP', 'holohedry': 'D_4h'}, {'bravais': 'tI', 'holohedry': 'D_4h'}],
        'laue_class': {'index': 2, 'schoenflies': 'C_4h'},
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_infh'},
        'o3_conjugates': [],
        'olive': 'Z_4^-',
        'orbifold': '2x',
        'order': 4,
        'polar': False,
        'principal_axis': [0, 0, 1],
        'product_form': {
            'count': {'direct': 0, 'semidirect': 0},
            'decomposable': False,
            'direct': [],
            'rotation_subgroup': {
                'improper_complements': [],
                'index': 2,
                'node': 'n01',
                'o3_class': 'C2',
                'schoenflies': 'C_2'
            },
            'semidirect': []
        },
        'rotation_subgroup': 'C_2',
        'schoenflies': 'S_4',
        'schur_multiplier': {'invariants': [], 'order': 1, 'other_classes': 0, 'spinor_class': 'trivial'},
        'symmetry_number': 2,
        'type': 'III'
    },
    'invariants': {
        'hilbert_series': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 2, 1]},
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
                'degree': 3,
                'generator': True,
                'poly': {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                'primary': False
            },
            {'degree': 3, 'generator': True, 'poly': {'1,1,1': Rational(1,1)}, 'primary': False},
            {
                'degree': 4,
                'generator': True,
                'poly': {'0,4,0': Rational(1,1), '2,2,0': Rational(-6,1), '4,0,0': Rational(1,1)},
                'primary': True
            },
            {
                'degree': 4,
                'generator': True,
                'poly': {'1,3,0': Rational(-1,1), '3,1,0': Rational(1,1)},
                'primary': False
            }
        ],
        'vector_pairs': [
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 3},
                    {'a': 1, 'b': 2, 'count': 4},
                    {'a': 1, 'b': 3, 'count': 8},
                    {'a': 1, 'b': 4, 'count': 10},
                    {'a': 1, 'b': 5, 'count': 17},
                    {'a': 2, 'b': 1, 'count': 4},
                    {'a': 2, 'b': 2, 'count': 10},
                    {'a': 2, 'b': 3, 'count': 14},
                    {'a': 2, 'b': 4, 'count': 24},
                    {'a': 3, 'b': 1, 'count': 8},
                    {'a': 3, 'b': 2, 'count': 14},
                    {'a': 3, 'b': 3, 'count': 26},
                    {'a': 4, 'b': 1, 'count': 10},
                    {'a': 4, 'b': 2, 'count': 24},
                    {'a': 5, 'b': 1, 'count': 17}
                ],
                'kinds': ['polar', 'polar'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'0,1,0;0,1,0': Rational(1,1), '1,0,0;1,0,0': Rational(1,1)},
                            {'0,1,0;1,0,0': Rational(-1,1), '1,0,0;0,1,0': Rational(1,1)},
                            {'0,0,1;0,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'0,1,0;0,1,1': Rational(-1,1), '1,0,0;1,0,1': Rational(1,1)},
                            {'0,1,0;1,0,1': Rational(1,1), '1,0,0;0,1,1': Rational(1,1)},
                            {'0,0,1;0,2,0': Rational(-1,1), '0,0,1;2,0,0': Rational(1,1)},
                            {'0,0,1;1,1,0': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'0,1,0;0,3,0': Rational(1,1), '1,0,0;3,0,0': Rational(1,1)},
                            {'0,1,0;1,2,0': Rational(-1,1), '1,0,0;2,1,0': Rational(1,1)},
                            {'0,1,0;2,1,0': Rational(1,1), '1,0,0;1,2,0': Rational(1,1)},
                            {'0,1,0;0,1,2': Rational(1,1), '1,0,0;1,0,2': Rational(1,1)},
                            {'0,1,0;3,0,0': Rational(-1,1), '1,0,0;0,3,0': Rational(1,1)},
                            {'0,1,0;1,0,2': Rational(-1,1), '1,0,0;0,1,2': Rational(1,1)},
                            {'0,0,1;0,2,1': Rational(1,1), '0,0,1;2,0,1': Rational(1,1)},
                            {'0,0,1;0,0,3': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(-1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'1,1,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(-1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,1,1;1,0,0': Rational(1,1), '1,0,1;0,1,0': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 2,
                        'basis': [
                            {'0,2,0;0,2,0': Rational(1,1), '2,0,0;2,0,0': Rational(1,1)},
                            {'0,2,0;1,1,0': Rational(-1,1), '2,0,0;1,1,0': Rational(1,1)},
                            {'0,2,0;2,0,0': Rational(1,1), '2,0,0;0,2,0': Rational(1,1)},
                            {'0,2,0;0,0,2': Rational(1,1), '2,0,0;0,0,2': Rational(1,1)},
                            {'1,1,0;0,2,0': Rational(-1,1), '1,1,0;2,0,0': Rational(1,1)},
                            {'1,1,0;1,1,0': Rational(1,1)},
                            {'0,1,1;0,1,1': Rational(1,1), '1,0,1;1,0,1': Rational(1,1)},
                            {'0,1,1;1,0,1': Rational(-1,1), '1,0,1;0,1,1': Rational(1,1)},
                            {'0,0,2;0,2,0': Rational(1,1), '0,0,2;2,0,0': Rational(1,1)},
                            {'0,0,2;0,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'0,3,0;0,1,0': Rational(1,1), '3,0,0;1,0,0': Rational(1,1)},
                            {'0,3,0;1,0,0': Rational(-1,1), '3,0,0;0,1,0': Rational(1,1)},
                            {'1,2,0;0,1,0': Rational(-1,1), '2,1,0;1,0,0': Rational(1,1)},
                            {'1,2,0;1,0,0': Rational(1,1), '2,1,0;0,1,0': Rational(1,1)},
                            {'0,2,1;0,0,1': Rational(1,1), '2,0,1;0,0,1': Rational(1,1)},
                            {'0,1,2;0,1,0': Rational(1,1), '1,0,2;1,0,0': Rational(1,1)},
                            {'0,1,2;1,0,0': Rational(-1,1), '1,0,2;0,1,0': Rational(1,1)},
                            {'0,0,3;0,0,1': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 2},
                    {'a': 1, 'b': 2, 'count': 4},
                    {'a': 1, 'b': 3, 'count': 8},
                    {'a': 1, 'b': 4, 'count': 10},
                    {'a': 1, 'b': 5, 'count': 16},
                    {'a': 2, 'b': 1, 'count': 4},
                    {'a': 2, 'b': 2, 'count': 10},
                    {'a': 2, 'b': 3, 'count': 14},
                    {'a': 2, 'b': 4, 'count': 24},
                    {'a': 3, 'b': 1, 'count': 8},
                    {'a': 3, 'b': 2, 'count': 14},
                    {'a': 3, 'b': 3, 'count': 26},
                    {'a': 4, 'b': 1, 'count': 11},
                    {'a': 4, 'b': 2, 'count': 24},
                    {'a': 5, 'b': 1, 'count': 16}
                ],
                'kinds': ['polar', 'axial'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'0,1,0;0,1,0': Rational(-1,1), '1,0,0;1,0,0': Rational(1,1)},
                            {'0,1,0;1,0,0': Rational(1,1), '1,0,0;0,1,0': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'0,1,0;0,1,1': Rational(-1,1), '1,0,0;1,0,1': Rational(1,1)},
                            {'0,1,0;1,0,1': Rational(1,1), '1,0,0;0,1,1': Rational(1,1)},
                            {'0,0,1;0,2,0': Rational(-1,1), '0,0,1;2,0,0': Rational(1,1)},
                            {'0,0,1;1,1,0': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'0,1,0;0,3,0': Rational(-1,1), '1,0,0;3,0,0': Rational(1,1)},
                            {'0,1,0;1,2,0': Rational(1,1), '1,0,0;2,1,0': Rational(1,1)},
                            {'0,1,0;2,1,0': Rational(-1,1), '1,0,0;1,2,0': Rational(1,1)},
                            {'0,1,0;0,1,2': Rational(-1,1), '1,0,0;1,0,2': Rational(1,1)},
                            {'0,1,0;3,0,0': Rational(1,1), '1,0,0;0,3,0': Rational(1,1)},
                            {'0,1,0;1,0,2': Rational(1,1), '1,0,0;0,1,2': Rational(1,1)},
                            {'0,0,1;0,2,1': Rational(-1,1), '0,0,1;2,0,1': Rational(1,1)},
                            {'0,0,1;1,1,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,1,1;1,0,0': Rational(-1,1), '1,0,1;0,1,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 2,
                        'basis': [
                            {'0,2,0;0,2,0': Rational(1,1), '2,0,0;2,0,0': Rational(1,1)},
                            {'0,2,0;1,1,0': Rational(-1,1), '2,0,0;1,1,0': Rational(1,1)},
                            {'0,2,0;2,0,0': Rational(1,1), '2,0,0;0,2,0': Rational(1,1)},
                            {'0,2,0;0,0,2': Rational(1,1), '2,0,0;0,0,2': Rational(1,1)},
                            {'1,1,0;0,2,0': Rational(-1,1), '1,1,0;2,0,0': Rational(1,1)},
                            {'1,1,0;1,1,0': Rational(1,1)},
                            {'0,1,1;0,1,1': Rational(1,1), '1,0,1;1,0,1': Rational(1,1)},
                            {'0,1,1;1,0,1': Rational(-1,1), '1,0,1;0,1,1': Rational(1,1)},
                            {'0,0,2;0,2,0': Rational(1,1), '0,0,2;2,0,0': Rational(1,1)},
                            {'0,0,2;0,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'0,3,0;0,1,0': Rational(-1,1), '3,0,0;1,0,0': Rational(1,1)},
                            {'0,3,0;1,0,0': Rational(1,1), '3,0,0;0,1,0': Rational(1,1)},
                            {'1,2,0;0,1,0': Rational(1,1), '2,1,0;1,0,0': Rational(1,1)},
                            {'1,2,0;1,0,0': Rational(-1,1), '2,1,0;0,1,0': Rational(1,1)},
                            {'0,2,1;0,0,1': Rational(-1,1), '2,0,1;0,0,1': Rational(1,1)},
                            {'1,1,1;0,0,1': Rational(1,1)},
                            {'0,1,2;0,1,0': Rational(-1,1), '1,0,2;1,0,0': Rational(1,1)},
                            {'0,1,2;1,0,0': Rational(1,1), '1,0,2;0,1,0': Rational(1,1)}
                        ]
                    }
                ]
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 3},
                    {'a': 1, 'b': 2, 'count': 4},
                    {'a': 1, 'b': 3, 'count': 8},
                    {'a': 1, 'b': 4, 'count': 11},
                    {'a': 1, 'b': 5, 'count': 17},
                    {'a': 2, 'b': 1, 'count': 4},
                    {'a': 2, 'b': 2, 'count': 10},
                    {'a': 2, 'b': 3, 'count': 14},
                    {'a': 2, 'b': 4, 'count': 24},
                    {'a': 3, 'b': 1, 'count': 8},
                    {'a': 3, 'b': 2, 'count': 14},
                    {'a': 3, 'b': 3, 'count': 26},
                    {'a': 4, 'b': 1, 'count': 11},
                    {'a': 4, 'b': 2, 'count': 24},
                    {'a': 5, 'b': 1, 'count': 17}
                ],
                'kinds': ['axial', 'axial'],
                'polynomials': [
                    {
                        'a': 1,
                        'b': 1,
                        'basis': [
                            {'0,1,0;0,1,0': Rational(1,1), '1,0,0;1,0,0': Rational(1,1)},
                            {'0,1,0;1,0,0': Rational(-1,1), '1,0,0;0,1,0': Rational(1,1)},
                            {'0,0,1;0,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 2,
                        'basis': [
                            {'0,1,0;0,1,1': Rational(1,1), '1,0,0;1,0,1': Rational(1,1)},
                            {'0,1,0;1,0,1': Rational(-1,1), '1,0,0;0,1,1': Rational(1,1)},
                            {'0,0,1;0,2,0': Rational(1,1), '0,0,1;2,0,0': Rational(1,1)},
                            {'0,0,1;0,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 1,
                        'b': 3,
                        'basis': [
                            {'0,1,0;0,3,0': Rational(1,1), '1,0,0;3,0,0': Rational(1,1)},
                            {'0,1,0;1,2,0': Rational(-1,1), '1,0,0;2,1,0': Rational(1,1)},
                            {'0,1,0;2,1,0': Rational(1,1), '1,0,0;1,2,0': Rational(1,1)},
                            {'0,1,0;0,1,2': Rational(1,1), '1,0,0;1,0,2': Rational(1,1)},
                            {'0,1,0;3,0,0': Rational(-1,1), '1,0,0;0,3,0': Rational(1,1)},
                            {'0,1,0;1,0,2': Rational(-1,1), '1,0,0;0,1,2': Rational(1,1)},
                            {'0,0,1;0,2,1': Rational(1,1), '0,0,1;2,0,1': Rational(1,1)},
                            {'0,0,1;0,0,3': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 1,
                        'basis': [
                            {'0,2,0;0,0,1': Rational(1,1), '2,0,0;0,0,1': Rational(1,1)},
                            {'0,1,1;0,1,0': Rational(1,1), '1,0,1;1,0,0': Rational(1,1)},
                            {'0,1,1;1,0,0': Rational(-1,1), '1,0,1;0,1,0': Rational(1,1)},
                            {'0,0,2;0,0,1': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 2,
                        'b': 2,
                        'basis': [
                            {'0,2,0;0,2,0': Rational(1,1), '2,0,0;2,0,0': Rational(1,1)},
                            {'0,2,0;1,1,0': Rational(-1,1), '2,0,0;1,1,0': Rational(1,1)},
                            {'0,2,0;2,0,0': Rational(1,1), '2,0,0;0,2,0': Rational(1,1)},
                            {'0,2,0;0,0,2': Rational(1,1), '2,0,0;0,0,2': Rational(1,1)},
                            {'1,1,0;0,2,0': Rational(-1,1), '1,1,0;2,0,0': Rational(1,1)},
                            {'1,1,0;1,1,0': Rational(1,1)},
                            {'0,1,1;0,1,1': Rational(1,1), '1,0,1;1,0,1': Rational(1,1)},
                            {'0,1,1;1,0,1': Rational(-1,1), '1,0,1;0,1,1': Rational(1,1)},
                            {'0,0,2;0,2,0': Rational(1,1), '0,0,2;2,0,0': Rational(1,1)},
                            {'0,0,2;0,0,2': Rational(1,1)}
                        ]
                    },
                    {
                        'a': 3,
                        'b': 1,
                        'basis': [
                            {'0,3,0;0,1,0': Rational(1,1), '3,0,0;1,0,0': Rational(1,1)},
                            {'0,3,0;1,0,0': Rational(-1,1), '3,0,0;0,1,0': Rational(1,1)},
                            {'1,2,0;0,1,0': Rational(-1,1), '2,1,0;1,0,0': Rational(1,1)},
                            {'1,2,0;1,0,0': Rational(1,1), '2,1,0;0,1,0': Rational(1,1)},
                            {'0,2,1;0,0,1': Rational(1,1), '2,0,1;0,0,1': Rational(1,1)},
                            {'0,1,2;0,1,0': Rational(1,1), '1,0,2;1,0,0': Rational(1,1)},
                            {'0,1,2;1,0,0': Rational(-1,1), '1,0,2;0,1,0': Rational(1,1)},
                            {'0,0,3;0,0,1': Rational(1,1)}
                        ]
                    }
                ]
            }
        ]
    },
    'level_couplings': {
        'file': 'data/level_couplings/S4.json.gz',
        'levels': [
            {
                'dimension': 1,
                'level': 'A',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 2, 1, 2]}, 'polar': {'count': [1, 0, 1, 2, 3]}},
                'series': {
                    'axial': {'denominator': [2, 4], 'numerator': [0, 1, 2, 0, 0, 1]},
                    'polar': {'denominator': [2, 4], 'numerator': [1, 0, 0, 2, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'B',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 2, 1, 2]}, 'polar': {'count': [1, 0, 1, 2, 3]}},
                'series': {
                    'axial': {'denominator': [2, 4], 'numerator': [0, 1, 2, 0, 0, 1]},
                    'polar': {'denominator': [2, 4], 'numerator': [1, 0, 0, 2, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '1E1',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 2, 1, 2]}, 'polar': {'count': [1, 0, 1, 2, 3]}},
                'series': {
                    'axial': {'denominator': [2, 4], 'numerator': [0, 1, 2, 0, 0, 1]},
                    'polar': {'denominator': [2, 4], 'numerator': [1, 0, 0, 2, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '2E1',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 2, 1, 2]}, 'polar': {'count': [1, 0, 1, 2, 3]}},
                'series': {
                    'axial': {'denominator': [2, 4], 'numerator': [0, 1, 2, 0, 0, 1]},
                    'polar': {'denominator': [2, 4], 'numerator': [1, 0, 0, 2, 1]}
                }
            },
            {
                'dimension': 3,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 3},
                        {'irrep': 'B', 'multiplicity': 2},
                        {'irrep': '1E1', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 7,
                    'splits_first_order': {'axial': [0, 1, 2], 'polar': [0, 1, 2]}
                },
                'rows': {'axial': {'count': [2, 7, 12, 15, 20]}, 'polar': {'count': [3, 6, 11, 16, 21]}},
                'series': {
                    'axial': {'denominator': [1, 4], 'numerator': [2, 5, 5, 3, 3]},
                    'polar': {'denominator': [1, 4], 'numerator': [3, 3, 5, 5, 2]}
                }
            },
            {
                'dimension': 5,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 7},
                        {'irrep': 'B', 'multiplicity': 6},
                        {'irrep': '1E1', 'multiplicity': 6}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 19,
                    'splits_first_order': {'axial': [0, 1, 2], 'polar': [0, 1, 2]}
                },
                'rows': {
                    'axial': {'count': [6, 19, 32, 43, 56]},
                    'polar': {'count': [7, 18, 31, 44, 57]}
                },
                'series': {
                    'axial': {'denominator': [1, 4], 'numerator': [6, 13, 13, 11, 7]},
                    'polar': {'denominator': [1, 4], 'numerator': [7, 11, 13, 13, 6]}
                }
            }
        ]
    },
    'orbifold': {
        'area': [1, 1],
        'cone_points': [
            {
                'direction': [Rational(0,1), Rational(0,1), Rational(1,1)],
                'orbit': 1,
                'order': 2,
                'stabilizer_node': 'n01',
                'vertex': 0
            }
        ],
        'cross_cap': True,
        'euler_characteristic': [1, 2],
        'generic': {'orbit': 0, 'stabilizer_node': 'n00'},
        'mirror': {'reason': 'no-mirror', 'value': None},
        'orientable': False,
        'orientation_space': {
            'base': 'rotation/C2#/orbifold',
            'seifert': {
                'b': -2,
                'base_orientable': True,
                'euler_number': [1, 1],
                'fibers': [
                    {'alpha': 2, 'beta': 1, 'cone_point': 0},
                    {'alpha': 2, 'beta': 1, 'cone_point': 1}
                ],
                'first_homology_order': 4,
                'genus': 0
            },
            'sheets': 2
        },
        'presentation': {
            'generators': [{'element': 1, 'side': 0}, {'element': 2, 'side': 1}],
            'relators': [
                {'power': 2, 'vertex_class': 0, 'word': [[0, -1]]},
                {'power': 1, 'vertex_class': 1, 'word': [[0, 1], [1, -1], [1, -1]]}
            ]
        },
        'region': {
            'angles': [[1, 1], [1, 2], [1, 1], [1, 2]],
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
                    'element': 2,
                    'from': 1,
                    'kind': 'glued',
                    'normal': [Rational(0,1), Rational(0,1), Rational(1,1)],
                    'partner': 2,
                    'sense': 'same',
                    'to': 2
                },
                {
                    'element': 3,
                    'from': 2,
                    'kind': 'glued',
                    'normal': [Rational(0,1), Rational(0,1), Rational(1,1)],
                    'partner': 1,
                    'sense': 'same',
                    'to': 3
                },
                {
                    'element': 1,
                    'from': 3,
                    'kind': 'glued',
                    'normal': [Rational(0,1), Rational(1,1), Rational(0,1)],
                    'partner': 0,
                    'sense': 'reversed',
                    'to': 0
                }
            ],
            'vertex_classes': [
                {'angle_sum': [1, 1], 'order': 2, 'stratum': 'cone point', 'vertices': [0]},
                {'angle_sum': [2, 1], 'order': 1, 'stratum': 'generic', 'vertices': [1, 2, 3]}
            ],
            'vertices': [
                [Rational(0,1), Rational(0,1), Rational(1,1)],
                [Rational(1,1), Rational(0,1), Rational(0,1)],
                [Rational(0,1), Rational(1,1), Rational(0,1)],
                [Rational(-1,1), Rational(0,1), Rational(0,1)]
            ]
        },
        'surface': 'projective plane',
        'symbol': 'rotation/S4#/group/orbifold'
    },
    'permutation_representations': {
        'actions': [
            {
                'class_cycle_types': [[[1, 4]], [[2, 2]], [[4, 1]], [[4, 1]]],
                'cosets': [0, 1, 2, 3],
                'degree': 4,
                'fixed_dimension': 3,
                'images': [[0, 1, 2, 3], [1, 0, 3, 2], [2, 3, 1, 0], [3, 2, 0, 1]],
                'seed': [Rational(1,1), Rational(2,1), Rational(4,1)],
                'shape': {'reason': 'depends-on-the-point', 'value': None},
                'subgroup_node': 'n00',
                'uniform_shapes': ['regular polygon', 'tetrahedron']
            },
            {
                'class_cycle_types': [[[1, 2]], [[1, 2]], [[2, 1]], [[2, 1]]],
                'cosets': [0, 2],
                'degree': 2,
                'fixed_dimension': 1,
                'images': [[0, 1], [0, 1], [1, 0], [1, 0]],
                'seed': [Rational(0,1), Rational(0,1), Rational(1,1)],
                'shape': 'segment',
                'subgroup_node': 'n01',
                'uniform_shapes': []
            },
            {
                'class_cycle_types': [[[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]]],
                'cosets': [0],
                'degree': 1,
                'fixed_dimension': 0,
                'images': [[0], [0], [0], [0]],
                'seed': [Rational(0,1), Rational(0,1), Rational(0,1)],
                'shape': 'point',
                'subgroup_node': 'n02',
                'uniform_shapes': []
            }
        ],
        'figures': [
            {
                'class_cycle_types': [[[1, 4]], [[2, 2]], [[4, 1]], [[4, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3],
                'degree': 4,
                'figure': {
                    'kind': 'point',
                    'orbit': 0,
                    'vector': [Rational(1,1), Rational(2,1), Rational(4,1)]
                },
                'hands': [[0, 1], [2, 3]],
                'images': [[0, 1, 2, 3], [1, 0, 3, 2], [2, 3, 1, 0], [3, 2, 0, 1]],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(11,21), 'size': 1},
                    {'copy': 2, 'cos': Rational(-16,21), 'size': 1},
                    {'copy': 3, 'cos': Rational(-16,21), 'size': 1}
                ],
                'rank': 4,
                'site_node': 'n00',
                'subgroup_node': 'n00',
                'vertex_shape': 'disphenoid',
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(4,1)],
                    [Rational(-1,1), Rational(-2,1), Rational(4,1)],
                    [Rational(-2,1), Rational(1,1), Rational(-4,1)],
                    [Rational(2,1), Rational(-1,1), Rational(-4,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 2]], [[1, 2]], [[2, 1]], [[2, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1]],
                'copies_per_vertex': 1,
                'cosets': [0, 2],
                'degree': 2,
                'figure': {
                    'kind': 'point',
                    'orbit': 1,
                    'vector': [Rational(0,1), Rational(0,1), Rational(1,1)]
                },
                'hands': [[0], [1]],
                'images': [[0, 1], [0, 1], [1, 0], [1, 0]],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {'copy': 1, 'cos': Rational(-1,1), 'size': 1}
                ],
                'rank': 2,
                'site_node': 'n01',
                'subgroup_node': 'n01',
                'vertex_shape': 'segment',
                'vertices': [
                    [Rational(0,1), Rational(0,1), Rational(1,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ]
            },
            {
                'class_cycle_types': [[[1, 1]], [[1, 1]], [[1, 1]], [[1, 1]]],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0]],
                'copies_per_vertex': 1,
                'cosets': [0],
                'degree': 1,
                'figure': {
                    'kind': 'point',
                    'orbit': 2,
                    'vector': [Rational(0,1), Rational(0,1), Rational(0,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [[0], [0], [0], [0]],
                'pair_classes': [{'copy': 0, 'size': 1}],
                'rank': 1,
                'site_node': 'n02',
                'subgroup_node': 'n02',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [[Rational(0,1), Rational(0,1), Rational(0,1)]]
            }
        ],
        'marks': {'columns': ['n00', 'n01', 'n02'], 'rows': [[4, 0, 0], [2, 2, 0], [1, 1, 1]]}
    },
    'schema': 'point-group-atlas/group/1',
    'subduction_basis': {
        'allowed_m': {
            'modulus': 4,
            'residues': [
                {'even': [0], 'irrep': 'A', 'irrep_id': 'A', 'odd': [2]},
                {'even': [2], 'irrep': 'B', 'irrep_id': 'B', 'odd': [0]},
                {'even': [3], 'irrep': '1E', 'irrep_id': '1E1', 'odd': [1]},
                {'even': [1], 'irrep': '2E', 'irrep_id': '2E1', 'odd': [3]}
            ]
        },
        'closed_form': {
            'abelian_index': 1,
            'abelian_part': 'S_2N',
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
            'flip': {'reason': 'not-defined-for-family', 'value': None},
            'multiplicity': [
                {'even': 'n_4(J,0)', 'irrep': 'A', 'irrep_id': 'A', 'odd': 'n_4(J,2)'},
                {'even': 'n_4(J,2)', 'irrep': 'B', 'irrep_id': 'B', 'odd': 'n_4(J,0)'},
                {'even': 'n_4(J,1)', 'irrep': '1E_1', 'irrep_id': '1E1', 'odd': 'n_4(J,1)'},
                {'even': 'n_4(J,1)', 'irrep': '2E_1', 'irrep_id': '2E1', 'odd': 'n_4(J,1)'}
            ],
            'parity_label_map': {'1E_1': '2E_1', '2E_1': '1E_1', 'A': 'B', 'B': 'A'},
            'parity_rule': 'D^(J,-(-1)^J)|G = (D^(J,(-1)^J)|G) (x) det_G: at the other parity a block keeps its kets and its label is multiplied by det_G (parity_label_map); inside a 2-D block the partner order, the sign of mu = 2 and the factor i are set by rule 4 at that parity (CONVENTIONS.md section 14.1)',
            'self_conjugacy_condition': 'm = 0 (mod N)',
            'structure_theorem': 'A = G n C_infh acts diagonally on |J,m>; either G = A (abelian) or [G:A] = 2 with the coset generated by one flip (the field flip, C_2x or sigma_v(xz)) sending m -> -m'
        },
        'enumerated': {
            'J_max': 10,
            'J_min': 0,
            'block_count': 121,
            'blocks': [
                {
                    'J': 0,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 4,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 4,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 4,
                    'kind': 'single_ket',
                    'seed_m': -7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 4,
                    'kind': 'single_ket',
                    'seed_m': 7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 4,
                    'kind': 'pm_pair',
                    'seed_m': 8,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 5,
                    'kind': 'pm_pair',
                    'seed_m': 8,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 4,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 4,
                    'kind': 'single_ket',
                    'seed_m': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 4,
                    'kind': 'single_ket',
                    'seed_m': -7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 4,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 4,
                    'kind': 'pm_pair',
                    'seed_m': 8,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 5,
                    'kind': 'pm_pair',
                    'seed_m': 8,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 4,
                    'kind': 'single_ket',
                    'seed_m': -7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 5,
                    'kind': 'single_ket',
                    'seed_m': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 4,
                    'kind': 'single_ket',
                    'seed_m': 7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 5,
                    'kind': 'single_ket',
                    'seed_m': -9,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -9}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 4}, {'e': Rational(1,1), 'm': -4}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 4,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 4},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -4}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 4,
                    'kind': 'pm_pair',
                    'seed_m': 8,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 8}, {'e': Rational(1,1), 'm': -8}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 5,
                    'kind': 'pm_pair',
                    'seed_m': 8,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 8},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -8}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 2}, {'e': Rational(1,1), 'm': -2}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 2,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 2},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -2}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 3,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 6}, {'e': Rational(1,1), 'm': -6}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 4,
                    'kind': 'pm_pair',
                    'seed_m': 6,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 6},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -6}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 5,
                    'kind': 'pm_pair',
                    'seed_m': 10,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 10}, {'e': Rational(1,1), 'm': -10}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': 'B',
                    'irrep_id': 'B',
                    'kappa': 6,
                    'kind': 'pm_pair',
                    'seed_m': 10,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 10},
                                {'e': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'm': -10}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 4,
                    'kind': 'single_ket',
                    'seed_m': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 5,
                    'kind': 'single_ket',
                    'seed_m': -9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -9}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 3,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 4,
                    'kind': 'single_ket',
                    'seed_m': -7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 5,
                    'kind': 'single_ket',
                    'seed_m': 9,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 9}], 'mu': 1}]
                }
            ],
            'vector_count': 121
        },
        'generating_function': {
            'denominator': [2, 4],
            'numerators': [
                {'coefficients': [1, 0, 0, 2, 1], 'irrep': 'A', 'irrep_id': 'A'},
                {'coefficients': [0, 1, 2, 0, 0, 1], 'irrep': 'B', 'irrep_id': 'B'},
                {'coefficients': [0, 1, 1, 1, 1], 'irrep': '1E', 'irrep_id': '1E1'},
                {'coefficients': [0, 1, 1, 1, 1], 'irrep': '2E', 'irrep_id': '2E1'}
            ]
        },
        'status': 'closed-form'
    },
    'subduction_embeddings': {
        'alternative_table_count': 1,
        'count': 3,
        'embeddings': [
            {
                'class_size': 1,
                'elements': [0],
                'id': 'n00',
                'monomorphism': {'count': 1, 'determined': True, 'distinct_subductions': 1, 'map': [0], 'setting': []},
                'normal': True,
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
                        'irrep': 'A',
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
                        'irrep': 'B',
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
                        'irrep': '1E1',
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
                        'irrep': '2E1',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 4, 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'},
                'transversal': [0, 1, 2, 3]
            },
            {
                'class_size': 1,
                'elements': [0, 1],
                'id': 'n01',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 1],
                    'setting': [
                        {'g_class': 'C2', 'g_index': 1, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'}
                    ]
                },
                'normal': True,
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
                        'irrep': 'A',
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
                        'irrep': 'B',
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
                        'irrep': '1E1',
                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                        'irrep': '2E1',
                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 2, 'o3_class': 'C2', 'order': 2, 'schoenflies': 'C_2'},
                'transversal': [0, 2]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 1, 3, 2],
                        'setting': [
                            {'g_class': 'C2', 'g_index': 1, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                            {'g_class': 'S43', 'g_index': 3, 'g_symbol': 'S_4^3', 'h_index': 2, 'h_symbol': 'S_4'}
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
                                'irrep': 'A',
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
                                'irrep': 'B',
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E1',
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E1',
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 2, 3],
                'id': 'n02',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3],
                    'setting': [
                        {'g_class': 'C2', 'g_index': 1, 'g_symbol': 'C_2', 'h_index': 1, 'h_symbol': 'C_2'},
                        {'g_class': 'S4', 'g_index': 2, 'g_symbol': 'S_4', 'h_index': 2, 'h_symbol': 'S_4'}
                    ]
                },
                'normal': True,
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
                        'irrep': 'A',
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
                        'irrep': 'B',
                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E1',
                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E1',
                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 1, 'o3_class': 'S4', 'order': 4, 'schoenflies': 'S_4'},
                'transversal': [0]
            }
        ],
        'embeddings_with_alternative_settings': 1
    },
    'subduction_o3': {
        'J_max_tabulated': 20,
        'domain': 'integer J',
        'embedding': {'id': 'S_4/standard'},
        'parities': {
            'g': {
                'increment': {'1E1': 2, '2E1': 2, 'A': 2, 'B': 2},
                'residues': [
                    {'1E1': 0, '2E1': 0, 'A': 1, 'B': 0},
                    {'1E1': 1, '2E1': 1, 'A': 1, 'B': 0},
                    {'1E1': 1, '2E1': 1, 'A': 1, 'B': 2},
                    {'1E1': 2, '2E1': 2, 'A': 1, 'B': 2}
                ],
                'table': [
                    {'1E1': 0, '2E1': 0, 'A': 1, 'B': 0},
                    {'1E1': 1, '2E1': 1, 'A': 1, 'B': 0},
                    {'1E1': 1, '2E1': 1, 'A': 1, 'B': 2},
                    {'1E1': 2, '2E1': 2, 'A': 1, 'B': 2},
                    {'1E1': 2, '2E1': 2, 'A': 3, 'B': 2},
                    {'1E1': 3, '2E1': 3, 'A': 3, 'B': 2},
                    {'1E1': 3, '2E1': 3, 'A': 3, 'B': 4},
                    {'1E1': 4, '2E1': 4, 'A': 3, 'B': 4},
                    {'1E1': 4, '2E1': 4, 'A': 5, 'B': 4},
                    {'1E1': 5, '2E1': 5, 'A': 5, 'B': 4},
                    {'1E1': 5, '2E1': 5, 'A': 5, 'B': 6},
                    {'1E1': 6, '2E1': 6, 'A': 5, 'B': 6},
                    {'1E1': 6, '2E1': 6, 'A': 7, 'B': 6},
                    {'1E1': 7, '2E1': 7, 'A': 7, 'B': 6},
                    {'1E1': 7, '2E1': 7, 'A': 7, 'B': 8},
                    {'1E1': 8, '2E1': 8, 'A': 7, 'B': 8},
                    {'1E1': 8, '2E1': 8, 'A': 9, 'B': 8},
                    {'1E1': 9, '2E1': 9, 'A': 9, 'B': 8},
                    {'1E1': 9, '2E1': 9, 'A': 9, 'B': 10},
                    {'1E1': 10, '2E1': 10, 'A': 9, 'B': 10},
                    {'1E1': 10, '2E1': 10, 'A': 11, 'B': 10}
                ]
            },
            'u': {
                'increment': {'1E1': 2, '2E1': 2, 'A': 2, 'B': 2},
                'residues': [
                    {'1E1': 0, '2E1': 0, 'A': 0, 'B': 1},
                    {'1E1': 1, '2E1': 1, 'A': 0, 'B': 1},
                    {'1E1': 1, '2E1': 1, 'A': 2, 'B': 1},
                    {'1E1': 2, '2E1': 2, 'A': 2, 'B': 1}
                ],
                'table': [
                    {'1E1': 0, '2E1': 0, 'A': 0, 'B': 1},
                    {'1E1': 1, '2E1': 1, 'A': 0, 'B': 1},
                    {'1E1': 1, '2E1': 1, 'A': 2, 'B': 1},
                    {'1E1': 2, '2E1': 2, 'A': 2, 'B': 1},
                    {'1E1': 2, '2E1': 2, 'A': 2, 'B': 3},
                    {'1E1': 3, '2E1': 3, 'A': 2, 'B': 3},
                    {'1E1': 3, '2E1': 3, 'A': 4, 'B': 3},
                    {'1E1': 4, '2E1': 4, 'A': 4, 'B': 3},
                    {'1E1': 4, '2E1': 4, 'A': 4, 'B': 5},
                    {'1E1': 5, '2E1': 5, 'A': 4, 'B': 5},
                    {'1E1': 5, '2E1': 5, 'A': 6, 'B': 5},
                    {'1E1': 6, '2E1': 6, 'A': 6, 'B': 5},
                    {'1E1': 6, '2E1': 6, 'A': 6, 'B': 7},
                    {'1E1': 7, '2E1': 7, 'A': 6, 'B': 7},
                    {'1E1': 7, '2E1': 7, 'A': 8, 'B': 7},
                    {'1E1': 8, '2E1': 8, 'A': 8, 'B': 7},
                    {'1E1': 8, '2E1': 8, 'A': 8, 'B': 9},
                    {'1E1': 9, '2E1': 9, 'A': 8, 'B': 9},
                    {'1E1': 9, '2E1': 9, 'A': 10, 'B': 9},
                    {'1E1': 10, '2E1': 10, 'A': 10, 'B': 9},
                    {'1E1': 10, '2E1': 10, 'A': 10, 'B': 11}
                ]
            }
        },
        'period': 4
    },
    'subgroup_lattice': {
        'counts': {
            'g_classes': 3,
            'g_classes_by_order': {'1': 1, '2': 1, '4': 1},
            'o3_classes': 3,
            'o3_classes_by_order': {'1': 1, '2': 1, '4': 1},
            'subgroups': 3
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
                    'upper_elements': [0, 1]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 2,
                'lower': 'n01',
                'upper': 'n02',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 1],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_2'],
                    'upper_elements': [0, 1, 2, 3]
                }
            }
        ],
        'nodes': [
            {
                'centralizer': {'elements': [0, 1, 2, 3], 'node': 'n02'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0]}],
                    'representative': {'class_ids': ['E'], 'elements': [0], 'poles': [{'kind': 'none'}], 'symbols': ['E']}
                },
                'id': 'n00',
                'index': 4,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3], 'node': 'n02'},
                'normalizer_order': 4,
                'o3_class': 'C1',
                'o3_schoenflies': 'C_1',
                'order': 1
            },
            {
                'centralizer': {'elements': [0, 1, 2, 3], 'node': 'n02'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1]}],
                    'representative': {
                        'class_ids': ['C2', 'E'],
                        'elements': [0, 1],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_2']
                    }
                },
                'id': 'n01',
                'index': 2,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3], 'node': 'n02'},
                'normalizer_order': 4,
                'o3_class': 'C2',
                'o3_schoenflies': 'C_2',
                'order': 2
            },
            {
                'centralizer': {'elements': [0, 1, 2, 3], 'node': 'n02'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 2, 3]}],
                    'representative': {
                        'class_ids': ['C2', 'E', 'S4', 'S43'],
                        'elements': [0, 1, 2, 3],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_2', 'S_4', 'S_4^3']
                    }
                },
                'id': 'n02',
                'index': 1,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3], 'node': 'n02'},
                'normalizer_order': 4,
                'o3_class': 'S4',
                'o3_schoenflies': 'S_4',
                'order': 4
            }
        ]
    },
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'A',
            'series': {
                'axial': {'denominator': [1, 2, 4], 'numerator': [1, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 2, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'B',
            'series': {
                'axial': {'denominator': [1, 2, 4], 'numerator': [1, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 2, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '1E1',
            'series': {
                'axial': {'denominator': [1, 2, 4], 'numerator': [1, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 2, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 2, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 8, '2,1': 4, '2,2': 10, '3,1': 8},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '2E1',
            'series': {
                'axial': {'denominator': [1, 2, 4], 'numerator': [1, 0, 0, 0, 1]},
                'polar': {'denominator': [2, 2, 4], 'numerator': [1, 0, 0, 2, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 21, '1,2': 40, '1,3': 68, '2,1': 40, '2,2': 82, '3,1': 68},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 20, '1,2': 40, '1,3': 68, '2,1': 40, '2,2': 82, '3,1': 68},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 21, '1,2': 40, '1,3': 68, '2,1': 40, '2,2': 82, '3,1': 68},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial': {'denominator': [1, 2, 4], 'numerator': [3, 4, 4, 4, 3]},
                'polar': {'denominator': [1, 2, 4], 'numerator': [3, 3, 5, 5, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 57, '1,2': 112, '1,3': 188, '2,1': 112, '2,2': 226, '3,1': 188},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 56, '1,2': 112, '1,3': 188, '2,1': 112, '2,2': 226, '3,1': 188},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 57, '1,2': 112, '1,3': 188, '2,1': 112, '2,2': 226, '3,1': 188},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial': {'denominator': [1, 2, 4], 'numerator': [7, 12, 12, 12, 7]},
                'polar': {'denominator': [1, 2, 4], 'numerator': [7, 11, 13, 13, 6]}
            }
        }
    ]
}
