# C7h (C_7h): data/json/C7h.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3t = {
    'cartesian_tensors': {
        'functions': [
            {
                'J': 0,
                'irreps': ['Ap'],
                'kind': 'polar',
                'name': 's',
                'poly': {'0,0,0': Rational(1,1)},
                'set': 's',
                'single_irrep': True,
                'space': 'polar-0'
            },
            {
                'J': 1,
                'irreps': ['1E1p', '2E1p'],
                'kind': 'polar',
                'name': 'p_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': False,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['1E1p', '2E1p'],
                'kind': 'polar',
                'name': 'p_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': False,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['App'],
                'kind': 'polar',
                'name': 'p_z',
                'poly': {'0,0,1': Rational(1,1)},
                'set': 'p',
                'single_irrep': True,
                'space': 'polar-1'
            },
            {
                'J': 2,
                'irreps': ['Ap'],
                'kind': 'polar',
                'name': 'd_z2',
                'poly': {'0,0,2': Rational(2,1), '0,2,0': Rational(-1,1), '2,0,0': Rational(-1,1)},
                'set': 'd',
                'single_irrep': True,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['1E2p', '2E2p'],
                'kind': 'polar',
                'name': 'd_x2-y2',
                'poly': {'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['1E2p', '2E2p'],
                'kind': 'polar',
                'name': 'd_xy',
                'poly': {'1,1,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['1E1pp', '2E1pp'],
                'kind': 'polar',
                'name': 'd_yz',
                'poly': {'0,1,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['1E1pp', '2E1pp'],
                'kind': 'polar',
                'name': 'd_zx',
                'poly': {'1,0,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 3,
                'irreps': ['App'],
                'kind': 'polar',
                'name': 'f_z3',
                'poly': {'0,0,3': Rational(2,1), '0,2,1': Rational(-3,1), '2,0,1': Rational(-3,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E1p', '2E1p'],
                'kind': 'polar',
                'name': 'f_xz2',
                'poly': {'1,0,2': Rational(4,1), '1,2,0': Rational(-1,1), '3,0,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E1p', '2E1p'],
                'kind': 'polar',
                'name': 'f_yz2',
                'poly': {'0,1,2': Rational(4,1), '0,3,0': Rational(-1,1), '2,1,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E2pp', '2E2pp'],
                'kind': 'polar',
                'name': 'f_z(x2-y2)',
                'poly': {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E2pp', '2E2pp'],
                'kind': 'polar',
                'name': 'f_xyz',
                'poly': {'1,1,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E3p', '2E3p'],
                'kind': 'polar',
                'name': 'f_x(x2-3y2)',
                'poly': {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E3p', '2E3p'],
                'kind': 'polar',
                'name': 'f_y(3x2-y2)',
                'poly': {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 1,
                'irreps': ['1E1pp', '2E1pp'],
                'kind': 'axial',
                'name': 'R_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': False,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['1E1pp', '2E1pp'],
                'kind': 'axial',
                'name': 'R_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': False,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['Ap'],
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
                        'irrep': 'Ap',
                        'multiplicity': 1
                    }
                ],
                'dim': 1,
                'harmonic_dim': 1,
                'id': 'polar-0',
                'kind': 'polar',
                'multiplicities': {'Ap': 1},
                'rank': 0
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,1,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E1p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E1p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'App',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'polar-1',
                'kind': 'polar',
                'multiplicities': {'1E1p': 1, '2E1p': 1, 'App': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}, {'0,0,2': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'Ap',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,2,0': Rational(-1,1),
                                '1,1,0': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E2p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,2,0': Rational(-1,1),
                                '1,1,0': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E2p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E1pp',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E1pp',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'polar-2',
                'kind': 'polar',
                'multiplicities': {'1E1pp': 1, '1E2p': 1, '2E1pp': 1, '2E2p': 1, 'Ap': 2},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {
                                '0,3,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,0': Rational(1,1),
                                '2,1,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,0': Rational(1,1)
                            },
                            {'0,1,2': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,2': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '1E1p',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,3,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,0': Rational(1,1),
                                '2,1,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,0': Rational(1,1)
                            },
                            {'0,1,2': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,2': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '2E1p',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,3,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,0': Rational(-3,1),
                                '2,1,0': (Rational(3,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,3,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,0': Rational(-3,1),
                                '2,1,0': (Rational(-3,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)}, {'0,0,3': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'App',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,2,1': Rational(-1,1),
                                '1,1,1': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,1': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E2pp',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,2,1': Rational(-1,1),
                                '1,1,1': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,1': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E2pp',
                        'multiplicity': 1
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'polar-3',
                'kind': 'polar',
                'multiplicities': {'1E1p': 2, '1E2pp': 1, '1E3p': 1, '2E1p': 2, '2E2pp': 1, '2E3p': 1, 'App': 2},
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
                        'irrep': 'Ap',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {
                                '0,4,0': Rational(-1,1),
                                '1,3,0': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '3,1,0': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '4,0,0': Rational(1,1)
                            },
                            {
                                '0,2,2': Rational(-1,1),
                                '1,1,2': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,2': Rational(1,1)
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '1E2p',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,4,0': Rational(-1,1),
                                '1,3,0': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '3,1,0': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '4,0,0': Rational(1,1)
                            },
                            {
                                '0,2,2': Rational(-1,1),
                                '1,1,2': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,2': Rational(1,1)
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '2E2p',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,4,0': Rational(1,1),
                                '1,3,0': (Rational(4,1)*exp(2*pi*I*Rational(1,4))),
                                '2,2,0': Rational(-6,1),
                                '3,1,0': (Rational(-4,1)*exp(2*pi*I*Rational(1,4))),
                                '4,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,4,0': Rational(1,1),
                                '1,3,0': (Rational(-4,1)*exp(2*pi*I*Rational(1,4))),
                                '2,2,0': Rational(-6,1),
                                '3,1,0': (Rational(4,1)*exp(2*pi*I*Rational(1,4))),
                                '4,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,3,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,1': Rational(1,1),
                                '2,1,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,1': Rational(1,1)
                            },
                            {'0,1,3': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,3': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '1E1pp',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,3,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,1': Rational(1,1),
                                '2,1,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,1': Rational(1,1)
                            },
                            {'0,1,3': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,3': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '2E1pp',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,3,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,1': Rational(-3,1),
                                '2,1,1': (Rational(3,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,1': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3pp',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,3,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,1': Rational(-3,1),
                                '2,1,1': (Rational(-3,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,1': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3pp',
                        'multiplicity': 1
                    }
                ],
                'dim': 15,
                'harmonic_dim': 9,
                'id': 'polar-4',
                'kind': 'polar',
                'multiplicities': {
                    '1E1pp': 2,
                    '1E2p': 2,
                    '1E3p': 1,
                    '1E3pp': 1,
                    '2E1pp': 2,
                    '2E2p': 2,
                    '2E3p': 1,
                    '2E3pp': 1,
                    'Ap': 3
                },
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q',
                        'irrep': 'Ap',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E1pp',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E1pp',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'axial-1',
                'kind': 'axial',
                'multiplicities': {'1E1pp': 1, '2E1pp': 1, 'Ap': 1},
                'rank': 1
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,1,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E1p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E1p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,2,0': Rational(1,1), '2,0,0': Rational(1,1)}, {'0,0,2': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'App',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,2,0': Rational(-1,1),
                                '1,1,0': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E2pp',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,2,0': Rational(-1,1),
                                '1,1,0': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E2pp',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'axial-2',
                'kind': 'axial',
                'multiplicities': {'1E1p': 1, '1E2pp': 1, '2E1p': 1, '2E2pp': 1, 'App': 2},
                'rank': 2
            },
            {
                'blocks': [
                    {
                        'basis': [{'0,2,1': Rational(1,1), '2,0,1': Rational(1,1)}, {'0,0,3': Rational(1,1)}],
                        'dim': 2,
                        'field': 'Q',
                        'irrep': 'Ap',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,2,1': Rational(-1,1),
                                '1,1,1': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,1': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E2p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,2,1': Rational(-1,1),
                                '1,1,1': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '2,0,1': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E2p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,3,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,0': Rational(1,1),
                                '2,1,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,0': Rational(1,1)
                            },
                            {'0,1,2': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,2': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '1E1pp',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,3,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,0': Rational(1,1),
                                '2,1,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,0': Rational(1,1)
                            },
                            {'0,1,2': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,2': Rational(1,1)}
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '2E1pp',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '0,3,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,0': Rational(-3,1),
                                '2,1,0': (Rational(3,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3pp',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '0,3,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '1,2,0': Rational(-3,1),
                                '2,1,0': (Rational(-3,1)*exp(2*pi*I*Rational(1,4))),
                                '3,0,0': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3pp',
                        'multiplicity': 1
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'axial-3',
                'kind': 'axial',
                'multiplicities': {'1E1pp': 2, '1E2p': 1, '1E3pp': 1, '2E1pp': 2, '2E2p': 1, '2E3pp': 1, 'Ap': 2},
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
                        'irrep': 'Ap',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(2,1),
                                '16': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': Rational(-2,1),
                                '26': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '13': Rational(1,1),
                                '23': Rational(-1,1),
                                '36': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '44': Rational(1,1),
                                '45': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '55': Rational(-1,1)
                            }
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '1E2p',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(2,1),
                                '16': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': Rational(-2,1),
                                '26': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '13': Rational(1,1),
                                '23': Rational(-1,1),
                                '36': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '44': Rational(1,1),
                                '45': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '55': Rational(-1,1)
                            }
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '2E2p',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': Rational(-1,1),
                                '16': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': Rational(1,1),
                                '26': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '66': Rational(-1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': Rational(-1,1),
                                '16': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': Rational(1,1),
                                '26': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '66': Rational(-1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(2,1),
                                '25': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '46': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(-1,1)
                            },
                            {
                                '15': Rational(2,1),
                                '24': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '46': Rational(1,1),
                                '56': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'34': Rational(1,1), '35': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '1E1pp',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(2,1),
                                '25': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '46': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(-1,1)
                            },
                            {
                                '15': Rational(2,1),
                                '24': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '46': Rational(1,1),
                                '56': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'34': Rational(1,1), '35': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 3,
                        'field': 'Q(zeta)',
                        'irrep': '2E1pp',
                        'multiplicity': 3
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(1,1),
                                '15': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '24': Rational(-1,1),
                                '25': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '46': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3pp',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(1,1),
                                '15': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '24': Rational(-1,1),
                                '25': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '46': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3pp',
                        'multiplicity': 1
                    }
                ],
                'dim': 21,
                'id': 'elastic',
                'kind': 'polar',
                'multiplicities': {
                    '1E1pp': 3,
                    '1E2p': 3,
                    '1E3p': 1,
                    '1E3pp': 1,
                    '2E1pp': 3,
                    '2E2p': 3,
                    '2E3p': 1,
                    '2E3pp': 1,
                    'Ap': 5
                },
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '16': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '26': Rational(1,1)
                            },
                            {
                                '12': Rational(1,1),
                                '16': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '21': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '26': Rational(-1,1)
                            },
                            {'13': Rational(1,1), '23': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'34': Rational(1,1), '35': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 4,
                        'field': 'Q(zeta)',
                        'irrep': '1E1p',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '16': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '26': Rational(1,1)
                            },
                            {
                                '12': Rational(1,1),
                                '16': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '21': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '26': Rational(-1,1)
                            },
                            {'13': Rational(1,1), '23': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'34': Rational(1,1), '35': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 4,
                        'field': 'Q(zeta)',
                        'irrep': '2E1p',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': Rational(-1,1),
                                '16': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '21': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '26': Rational(-2,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': Rational(-1,1),
                                '16': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '21': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '26': Rational(-2,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3p',
                        'multiplicity': 1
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
                        'irrep': 'App',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(1,1),
                                '15': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '24': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '25': Rational(1,1)
                            },
                            {
                                '31': Rational(1,1),
                                '32': Rational(-1,1),
                                '36': (Rational(2,1)*exp(2*pi*I*Rational(1,4)))
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '1E2pp',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(1,1),
                                '15': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '24': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '25': Rational(1,1)
                            },
                            {
                                '31': Rational(1,1),
                                '32': Rational(-1,1),
                                '36': (Rational(-2,1)*exp(2*pi*I*Rational(1,4)))
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '2E2pp',
                        'multiplicity': 2
                    }
                ],
                'dim': 18,
                'id': 'piezoelectric',
                'kind': 'polar',
                'multiplicities': {'1E1p': 4, '1E2pp': 2, '1E3p': 1, '2E1p': 4, '2E2pp': 2, '2E3p': 1, 'App': 4},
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
                        'irrep': 'Ap',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {
                                '13': Rational(1,1),
                                '23': Rational(-1,1),
                                '63': (Rational(2,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '41': Rational(1,1),
                                '42': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '51': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '52': Rational(1,1)
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '1E2p',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '13': Rational(1,1),
                                '23': Rational(-1,1),
                                '63': (Rational(-2,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '41': Rational(1,1),
                                '42': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '51': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '52': Rational(1,1)
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '2E2p',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '22': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '62': Rational(1,1)
                            },
                            {
                                '12': Rational(1,1),
                                '21': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': Rational(-1,1),
                                '62': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'31': Rational(1,1), '32': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'43': Rational(1,1), '53': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 4,
                        'field': 'Q(zeta)',
                        'irrep': '1E1pp',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '22': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '62': Rational(1,1)
                            },
                            {
                                '12': Rational(1,1),
                                '21': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': Rational(-1,1),
                                '62': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'31': Rational(1,1), '32': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {'43': Rational(1,1), '53': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 4,
                        'field': 'Q(zeta)',
                        'irrep': '2E1pp',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '21': Rational(-1,1),
                                '22': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '62': Rational(-2,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3pp',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '21': Rational(-1,1),
                                '22': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '62': Rational(-2,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3pp',
                        'multiplicity': 1
                    }
                ],
                'dim': 18,
                'id': 'electrogyration',
                'kind': 'axial',
                'multiplicities': {'1E1pp': 4, '1E2p': 2, '1E3pp': 1, '2E1pp': 4, '2E2p': 2, '2E3pp': 1, 'Ap': 4},
                'rank': 3
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'11': Rational(2,1), '22': Rational(2,1), '66': Rational(1,1)},
                            {'12': Rational(2,1), '21': Rational(2,1), '66': Rational(-1,1)},
                            {'13': Rational(1,1), '23': Rational(1,1)},
                            {
                                '16': Rational(1,1),
                                '26': Rational(-1,1),
                                '61': Rational(-1,1),
                                '62': Rational(1,1)
                            },
                            {'31': Rational(1,1), '32': Rational(1,1)},
                            {'33': Rational(1,1)},
                            {'44': Rational(1,1), '55': Rational(1,1)},
                            {'45': Rational(1,1), '54': Rational(-1,1)}
                        ],
                        'dim': 8,
                        'field': 'Q',
                        'irrep': 'Ap',
                        'multiplicity': 8
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(2,1),
                                '16': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': Rational(-2,1),
                                '26': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '62': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '12': Rational(2,1),
                                '16': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '21': Rational(-2,1),
                                '26': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '62': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '13': Rational(1,1),
                                '23': Rational(-1,1),
                                '63': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '31': Rational(1,1),
                                '32': Rational(-1,1),
                                '36': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '44': Rational(1,1),
                                '45': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '54': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '55': Rational(-1,1)
                            }
                        ],
                        'dim': 5,
                        'field': 'Q(zeta)',
                        'irrep': '1E2p',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(2,1),
                                '16': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '22': Rational(-2,1),
                                '26': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '62': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '12': Rational(2,1),
                                '16': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '21': Rational(-2,1),
                                '26': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '62': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '13': Rational(1,1),
                                '23': Rational(-1,1),
                                '63': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '31': Rational(1,1),
                                '32': Rational(-1,1),
                                '36': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '44': Rational(1,1),
                                '45': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '54': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '55': Rational(-1,1)
                            }
                        ],
                        'dim': 5,
                        'field': 'Q(zeta)',
                        'irrep': '2E2p',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': Rational(-1,1),
                                '16': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '21': Rational(-1,1),
                                '22': Rational(1,1),
                                '26': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '62': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '66': Rational(-1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '11': Rational(1,1),
                                '12': Rational(-1,1),
                                '16': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '21': Rational(-1,1),
                                '22': Rational(1,1),
                                '26': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '61': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '62': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '66': Rational(-1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(2,1),
                                '25': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '64': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '65': Rational(-1,1)
                            },
                            {
                                '15': Rational(2,1),
                                '24': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '64': Rational(1,1),
                                '65': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'34': Rational(1,1), '35': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {
                                '41': Rational(2,1),
                                '46': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '52': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(-1,1)
                            },
                            {
                                '42': Rational(2,1),
                                '46': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '51': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(1,1)
                            },
                            {'43': Rational(1,1), '53': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 6,
                        'field': 'Q(zeta)',
                        'irrep': '1E1pp',
                        'multiplicity': 6
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(2,1),
                                '25': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '64': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '65': Rational(-1,1)
                            },
                            {
                                '15': Rational(2,1),
                                '24': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '64': Rational(1,1),
                                '65': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'34': Rational(1,1), '35': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {
                                '41': Rational(2,1),
                                '46': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '52': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(-1,1)
                            },
                            {
                                '42': Rational(2,1),
                                '46': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '51': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(1,1)
                            },
                            {'43': Rational(1,1), '53': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 6,
                        'field': 'Q(zeta)',
                        'irrep': '2E1pp',
                        'multiplicity': 6
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(1,1),
                                '15': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '24': Rational(-1,1),
                                '25': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '64': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '65': Rational(1,1)
                            },
                            {
                                '41': Rational(1,1),
                                '42': Rational(-1,1),
                                '46': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '51': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '52': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(1,1)
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '1E3pp',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '14': Rational(1,1),
                                '15': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '24': Rational(-1,1),
                                '25': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '64': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '65': Rational(1,1)
                            },
                            {
                                '41': Rational(1,1),
                                '42': Rational(-1,1),
                                '46': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '51': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '52': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '56': Rational(1,1)
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '2E3pp',
                        'multiplicity': 2
                    }
                ],
                'dim': 36,
                'id': 'photoelastic',
                'kind': 'polar',
                'multiplicities': {
                    '1E1pp': 6,
                    '1E2p': 5,
                    '1E3p': 1,
                    '1E3pp': 2,
                    '2E1pp': 6,
                    '2E2p': 5,
                    '2E3p': 1,
                    '2E3pp': 2,
                    'Ap': 8
                },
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
                            {
                                '1112': Rational(1,1),
                                '1222': Rational(3,1),
                                '2111': Rational(-3,1),
                                '2122': Rational(-1,1)
                            },
                            {'1133': Rational(1,1), '2233': Rational(1,1)},
                            {'1233': Rational(1,1), '2133': Rational(-1,1)},
                            {'3113': Rational(1,1), '3223': Rational(1,1)},
                            {'3333': Rational(1,1)}
                        ],
                        'dim': 6,
                        'field': 'Q',
                        'irrep': 'Ap',
                        'multiplicity': 6
                    },
                    {
                        'basis': [
                            {
                                '1111': Rational(1,1),
                                '1122': Rational(1,1),
                                '1222': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '2111': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '2112': Rational(-1,1),
                                '2222': Rational(-1,1)
                            },
                            {
                                '1112': Rational(1,1),
                                '1122': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '1222': Rational(-3,1),
                                '2111': Rational(-3,1),
                                '2112': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '2122': Rational(1,1)
                            },
                            {
                                '1133': Rational(1,1),
                                '1233': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '2133': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '2233': Rational(-1,1)
                            },
                            {
                                '3113': Rational(1,1),
                                '3123': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '3223': Rational(-1,1)
                            }
                        ],
                        'dim': 4,
                        'field': 'Q(zeta)',
                        'irrep': '1E2p',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {
                                '1111': Rational(1,1),
                                '1122': Rational(1,1),
                                '1222': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '2111': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '2112': Rational(-1,1),
                                '2222': Rational(-1,1)
                            },
                            {
                                '1112': Rational(1,1),
                                '1122': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '1222': Rational(-3,1),
                                '2111': Rational(-3,1),
                                '2112': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '2122': Rational(1,1)
                            },
                            {
                                '1133': Rational(1,1),
                                '1233': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '2133': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '2233': Rational(-1,1)
                            },
                            {
                                '3113': Rational(1,1),
                                '3123': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '3223': Rational(-1,1)
                            }
                        ],
                        'dim': 4,
                        'field': 'Q(zeta)',
                        'irrep': '2E2p',
                        'multiplicity': 4
                    },
                    {
                        'basis': [
                            {
                                '1111': Rational(1,1),
                                '1112': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '1122': Rational(-1,1),
                                '1222': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '2111': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '2112': Rational(-1,1),
                                '2122': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '2222': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '1111': Rational(1,1),
                                '1112': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '1122': Rational(-1,1),
                                '1222': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '2111': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '2112': Rational(-1,1),
                                '2122': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '2222': Rational(1,1)
                            }
                        ],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E3p',
                        'multiplicity': 1
                    },
                    {
                        'basis': [
                            {
                                '1113': Rational(1,1),
                                '1223': Rational(1,1),
                                '2113': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '2223': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '1123': Rational(1,1),
                                '1223': (Rational(2,1)*exp(2*pi*I*Rational(1,4))),
                                '2113': Rational(-2,1),
                                '2123': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'1333': Rational(1,1), '2333': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))},
                            {
                                '3111': Rational(3,1),
                                '3112': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '3122': Rational(1,1),
                                '3222': (Rational(3,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'3133': Rational(1,1), '3233': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 5,
                        'field': 'Q(zeta)',
                        'irrep': '1E1pp',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {
                                '1113': Rational(1,1),
                                '1223': Rational(1,1),
                                '2113': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '2223': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '1123': Rational(1,1),
                                '1223': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                '2113': Rational(-2,1),
                                '2123': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'1333': Rational(1,1), '2333': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))},
                            {
                                '3111': Rational(3,1),
                                '3112': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '3122': Rational(1,1),
                                '3222': (Rational(-3,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {'3133': Rational(1,1), '3233': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))}
                        ],
                        'dim': 5,
                        'field': 'Q(zeta)',
                        'irrep': '2E1pp',
                        'multiplicity': 5
                    },
                    {
                        'basis': [
                            {
                                '1113': Rational(1,1),
                                '1123': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '1223': Rational(-1,1),
                                '2113': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '2123': Rational(-1,1),
                                '2223': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '3111': Rational(1,1),
                                '3112': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                '3122': Rational(-1,1),
                                '3222': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '1E3pp',
                        'multiplicity': 2
                    },
                    {
                        'basis': [
                            {
                                '1113': Rational(1,1),
                                '1123': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '1223': Rational(-1,1),
                                '2113': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '2123': Rational(-1,1),
                                '2223': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            },
                            {
                                '3111': Rational(1,1),
                                '3112': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                '3122': Rational(-1,1),
                                '3222': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            }
                        ],
                        'dim': 2,
                        'field': 'Q(zeta)',
                        'irrep': '2E3pp',
                        'multiplicity': 2
                    }
                ],
                'dim': 30,
                'id': 'third-harmonic',
                'kind': 'polar',
                'multiplicities': {
                    '1E1pp': 5,
                    '1E2p': 4,
                    '1E3p': 1,
                    '1E3pp': 2,
                    '2E1pp': 5,
                    '2E2p': 4,
                    '2E3p': 1,
                    '2E3pp': 2,
                    'Ap': 6
                },
                'rank': 4
            },
            {
                'dim': 81,
                'id': 'general-4',
                'kind': 'polar',
                'multiplicities': {
                    '1E1pp': 16,
                    '1E2p': 10,
                    '1E3p': 1,
                    '1E3pp': 4,
                    '2E1pp': 16,
                    '2E2p': 10,
                    '2E3p': 1,
                    '2E3pp': 4,
                    'Ap': 19
                },
                'rank': 4
            }
        ]
    },
    'character_table': {
        'class_count': 14,
        'classes': [
            {
                'ambivalent': True,
                'angle': [0, 1],
                'axis_order_n': 1,
                'axis_type': 'identity',
                'centralizer_order': 14,
                'det': 1,
                'display': 'E',
                'element_order': 1,
                'id': 'E',
                'inverse_class': 'E',
                'label': 'E',
                'pole': {'kind': 'none'},
                'power_map': 'E',
                'power_maps': {'2': 'E', '7': 'E'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [1, 7],
                'axis_order_n': 7,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': 1,
                'display': 'C_{7}',
                'element_order': 7,
                'id': 'C7',
                'inverse_class': 'C76',
                'label': 'C_7',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C72',
                'power_maps': {'2': 'C72', '7': 'E'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [2, 7],
                'axis_order_n': 7,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': 1,
                'display': 'C_{7}^{2}',
                'element_order': 7,
                'id': 'C72',
                'inverse_class': 'C75',
                'label': 'C_7^2',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C74',
                'power_maps': {'2': 'C74', '7': 'E'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [3, 7],
                'axis_order_n': 7,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': 1,
                'display': 'C_{7}^{3}',
                'element_order': 7,
                'id': 'C73',
                'inverse_class': 'C74',
                'label': 'C_7^3',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C76',
                'power_maps': {'2': 'C76', '7': 'E'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [4, 7],
                'axis_order_n': 7,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': 1,
                'display': 'C_{7}^{4}',
                'element_order': 7,
                'id': 'C74',
                'inverse_class': 'C73',
                'label': 'C_7^4',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C7',
                'power_maps': {'2': 'C7', '7': 'E'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [5, 7],
                'axis_order_n': 7,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': 1,
                'display': 'C_{7}^{5}',
                'element_order': 7,
                'id': 'C75',
                'inverse_class': 'C72',
                'label': 'C_7^5',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C73',
                'power_maps': {'2': 'C73', '7': 'E'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [6, 7],
                'axis_order_n': 7,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': 1,
                'display': 'C_{7}^{6}',
                'element_order': 7,
                'id': 'C76',
                'inverse_class': 'C7',
                'label': 'C_7^6',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C75',
                'power_maps': {'2': 'C75', '7': 'E'},
                'size': 1
            },
            {
                'ambivalent': True,
                'angle': [0, 1],
                'axis_order_n': 2,
                'axis_type': 'horizontal-mirror',
                'centralizer_order': 14,
                'det': -1,
                'display': '\\sigma_{h}',
                'element_order': 2,
                'id': 'sh',
                'inverse_class': 'sh',
                'label': 'sigma_h',
                'pole': {
                    'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                    'kind': 'plane_normal'
                },
                'power_map': 'E',
                'power_maps': {'2': 'E', '7': 'sh'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [1, 7],
                'axis_order_n': 14,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': -1,
                'display': 'S_{7}',
                'element_order': 14,
                'id': 'S7',
                'inverse_class': 'S713',
                'label': 'S_7',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C72',
                'power_maps': {'2': 'C72', '7': 'sh'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [2, 7],
                'axis_order_n': 14,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': -1,
                'display': 'S_{7}^{9}',
                'element_order': 14,
                'id': 'S79',
                'inverse_class': 'S75',
                'label': 'S_7^9',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C74',
                'power_maps': {'2': 'C74', '7': 'sh'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [3, 7],
                'axis_order_n': 14,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': -1,
                'display': 'S_{7}^{3}',
                'element_order': 14,
                'id': 'S73',
                'inverse_class': 'S711',
                'label': 'S_7^3',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C76',
                'power_maps': {'2': 'C76', '7': 'sh'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [4, 7],
                'axis_order_n': 14,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': -1,
                'display': 'S_{7}^{11}',
                'element_order': 14,
                'id': 'S711',
                'inverse_class': 'S73',
                'label': 'S_7^11',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C7',
                'power_maps': {'2': 'C7', '7': 'sh'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [5, 7],
                'axis_order_n': 14,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': -1,
                'display': 'S_{7}^{5}',
                'element_order': 14,
                'id': 'S75',
                'inverse_class': 'S79',
                'label': 'S_7^5',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C73',
                'power_maps': {'2': 'C73', '7': 'sh'},
                'size': 1
            },
            {
                'ambivalent': False,
                'angle': [6, 7],
                'axis_order_n': 14,
                'axis_type': 'principal',
                'centralizer_order': 14,
                'det': -1,
                'display': 'S_{7}^{13}',
                'element_order': 14,
                'id': 'S713',
                'inverse_class': 'S7',
                'label': 'S_7^13',
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'power_map': 'C75',
                'power_maps': {'2': 'C75', '7': 'sh'},
                'size': 1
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
                    Rational(1,1),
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
                'display': "A'",
                'frobenius_schur': 1,
                'id': 'Ap',
                'image': 'C_1',
                'kernel': 'n03',
                'label': "A'",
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
                        [[Rational(1,1)]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "A'",
                'pair_label': None
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                ],
                'conjugate_of': '2E1p',
                'dim': 1,
                'display': "{}^{1}E_{1}'",
                'frobenius_schur': 0,
                'id': '1E1p',
                'image': 'C_7',
                'kernel': 'n01',
                'label': "1E_1'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "1E_1'",
                'pair_label': "E_1'"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    Rational(1,1),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7)))
                ],
                'conjugate_of': '1E1p',
                'dim': 1,
                'display': "{}^{2}E_{1}'",
                'frobenius_schur': 0,
                'id': '2E1p',
                'image': 'C_7',
                'kernel': 'n01',
                'label': "2E_1'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[Rational(1,1)]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "2E_1'",
                'pair_label': "E_1'"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                ],
                'conjugate_of': '2E2p',
                'dim': 1,
                'display': "{}^{1}E_{2}'",
                'frobenius_schur': 0,
                'id': '1E2p',
                'image': 'C_7',
                'kernel': 'n01',
                'label': "1E_2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "1E_2'",
                'pair_label': "E_2'"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7)))
                ],
                'conjugate_of': '1E2p',
                'dim': 1,
                'display': "{}^{2}E_{2}'",
                'frobenius_schur': 0,
                'id': '2E2p',
                'image': 'C_7',
                'kernel': 'n01',
                'label': "2E_2'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "2E_2'",
                'pair_label': "E_2'"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7)))
                ],
                'conjugate_of': '2E3p',
                'dim': 1,
                'display': "{}^{1}E_{3}'",
                'frobenius_schur': 0,
                'id': '1E3p',
                'image': 'C_7',
                'kernel': 'n01',
                'label': "1E_3'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "1E_3'",
                'pair_label': "E_3'"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7)))
                ],
                'conjugate_of': '1E3p',
                'dim': 1,
                'display': "{}^{2}E_{3}'",
                'frobenius_schur': 0,
                'id': '2E3p',
                'image': 'C_7',
                'kernel': 'n01',
                'label': "2E_3'",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "2E_3'",
                'pair_label': "E_3'"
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
                    Rational(1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(-1,1),
                    Rational(-1,1)
                ],
                'conjugate_of': None,
                'dim': 1,
                'display': "A''",
                'frobenius_schur': 1,
                'id': 'App',
                'image': 'C_2',
                'kernel': 'n02',
                'label': "A''",
                'matrices': {
                    'by_element': [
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
                        [[Rational(-1,1)]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "A''",
                'pair_label': None
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                ],
                'conjugate_of': '2E1pp',
                'dim': 1,
                'display': "{}^{1}E_{1}''",
                'frobenius_schur': 0,
                'id': '1E1pp',
                'image': 'C_14',
                'kernel': 'n00',
                'label': "1E_1''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "1E_1''",
                'pair_label': "E_1''"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    Rational(-1,1),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,7)))
                ],
                'conjugate_of': '1E1pp',
                'dim': 1,
                'display': "{}^{2}E_{1}''",
                'frobenius_schur': 0,
                'id': '2E1pp',
                'image': 'C_14',
                'kernel': 'n00',
                'label': "2E_1''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[Rational(-1,1)]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "2E_1''",
                'pair_label': "E_1''"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                ],
                'conjugate_of': '2E2pp',
                'dim': 1,
                'display': "{}^{1}E_{2}''",
                'frobenius_schur': 0,
                'id': '1E2pp',
                'image': 'C_14',
                'kernel': 'n00',
                'label': "1E_2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "1E_2''",
                'pair_label': "E_2''"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7)))
                ],
                'conjugate_of': '1E2pp',
                'dim': 1,
                'display': "{}^{2}E_{2}''",
                'frobenius_schur': 0,
                'id': '2E2pp',
                'image': 'C_14',
                'kernel': 'n00',
                'label': "2E_2''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "2E_2''",
                'pair_label': "E_2''"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,7)))
                ],
                'conjugate_of': '2E3pp',
                'dim': 1,
                'display': "{}^{1}E_{3}''",
                'frobenius_schur': 0,
                'id': '1E3pp',
                'image': 'C_14',
                'kernel': 'n00',
                'label': "1E_3''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "1E_3''",
                'pair_label': "E_3''"
            },
            {
                'bethe': {'reason': 'not-in-source', 'value': None},
                'bilbao': {'reason': 'not-in-source', 'value': None},
                'chi': [
                    Rational(1,1),
                    (Rational(1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,1)*exp(2*pi*I*Rational(3,7))),
                    Rational(-1,1),
                    (Rational(-1,1)*exp(2*pi*I*Rational(4,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(1,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(2,7))),
                    (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7))),
                    (Rational(-1,1)*exp(2*pi*I*Rational(3,7)))
                ],
                'conjugate_of': '1E3pp',
                'dim': 1,
                'display': "{}^{2}E_{3}''",
                'frobenius_schur': 0,
                'id': '2E3pp',
                'image': 'C_14',
                'kernel': 'n00',
                'label': "2E_3''",
                'matrices': {
                    'by_element': [
                        [[Rational(1,1)]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [
                            [
                                (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(1,7)) + Rational(-1,1)*exp(2*pi*I*Rational(2,7)) + Rational(-1,1)*exp(2*pi*I*Rational(3,7)) + Rational(-1,1)*exp(2*pi*I*Rational(4,7)) + Rational(-1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(1,1)*exp(2*pi*I*Rational(3,7)))]],
                        [[Rational(-1,1)]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(4,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(1,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(5,7)))]],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(2,7)))]],
                        [
                            [
                                (Rational(1,1) + Rational(1,1)*exp(2*pi*I*Rational(1,7)) + Rational(1,1)*exp(2*pi*I*Rational(2,7)) + Rational(1,1)*exp(2*pi*I*Rational(3,7)) + Rational(1,1)*exp(2*pi*I*Rational(4,7)) + Rational(1,1)*exp(2*pi*I*Rational(5,7)))
                            ]
                        ],
                        [[(Rational(-1,1)*exp(2*pi*I*Rational(3,7)))]]
                    ],
                    'construction': {'method': 'linear', 'note': 'D(g) = [chi(g)]'},
                    'dim': 1,
                    'unitary': True
                },
                'mulliken': "2E_3''",
                'pair_label': "E_3''"
            }
        ]
    },
    'clebsch_gordan': {
        'irreps': [
            'Ap',
            '1E1p',
            '2E1p',
            '1E2p',
            '2E2p',
            '1E3p',
            '2E3p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp'
        ],
        'kind': 'table',
        'products': [
            {
                'a': 'Ap',
                'b': 'Ap',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '1E1p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '2E1p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '1E2p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '2E2p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '1E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '2E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': 'App',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '1E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'Ap',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '1E1p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '2E1p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '1E2p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '2E2p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '1E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '2E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': 'App',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '1E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1p',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '2E1p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '1E2p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '2E2p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '1E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '2E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': 'App',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '1E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1p',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '1E2p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '2E2p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '1E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '2E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': 'App',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '1E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2p',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': '2E2p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': '1E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': '2E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': 'App',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': '1E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2p',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': '1E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': '2E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': 'App',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': '1E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3p',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': '2E3p',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': 'App',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': '1E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'App',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3p',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1pp',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': 'App',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': '1E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': 'App',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': '1E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E1pp',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': '2E1pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E1pp',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': '1E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E2pp',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': '2E2pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E3p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E2pp',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E2p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': '1E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '2E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '1E3pp',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': 'Ap',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            },
            {
                'a': '2E3pp',
                'b': '2E3pp',
                'couplings': [
                    {
                        'N': Rational(1,1),
                        'c': '1E1p',
                        'kappa': 1,
                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1, 'k': 1}]}],
                        'separation': 'unique'
                    }
                ]
            }
        ]
    },
    'elements': {
        'count': 14,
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
                'angle': [1, 7],
                'class_id': 'C7',
                'class_label': 'C_7',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 7]}},
                'index': 1,
                'inverse': 6,
                'matrix': [
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_7^+', 'root': 'C_7', 'sense': '+'},
                'order': 7,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_7'
            },
            {
                'angle': [2, 7],
                'class_id': 'C72',
                'class_label': 'C_7^2',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [2, 7]}},
                'index': 2,
                'inverse': 5,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_7^2+', 'root': 'C_7^2', 'sense': '+'},
                'order': 7,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_7^2'
            },
            {
                'angle': [3, 7],
                'class_id': 'C73',
                'class_label': 'C_7^3',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [3, 7]}},
                'index': 3,
                'inverse': 4,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_7^3+', 'root': 'C_7^3', 'sense': '+'},
                'order': 7,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_7^3'
            },
            {
                'angle': [4, 7],
                'class_id': 'C74',
                'class_label': 'C_7^4',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-3, 7]}},
                'index': 4,
                'inverse': 3,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_7^4-', 'root': 'C_7^4', 'sense': '-'},
                'order': 7,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_7^4'
            },
            {
                'angle': [5, 7],
                'class_id': 'C75',
                'class_label': 'C_7^5',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-2, 7]}},
                'index': 5,
                'inverse': 2,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_7^5-', 'root': 'C_7^5', 'sense': '-'},
                'order': 7,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_7^5'
            },
            {
                'angle': [6, 7],
                'class_id': 'C76',
                'class_label': 'C_7^6',
                'det': 1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-1, 7]}},
                'index': 6,
                'inverse': 1,
                'matrix': [
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'C_7^6-', 'root': 'C_7^6', 'sense': '-'},
                'order': 7,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'C_7^6'
            },
            {
                'angle': [0, 1],
                'class_id': 'sh',
                'class_label': 'sigma_h',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 2]}},
                'index': 7,
                'inverse': 7,
                'matrix': [
                    [Rational(1,1), Rational(0,1), Rational(0,1)],
                    [Rational(0,1), Rational(1,1), Rational(0,1)],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'sigma_h', 'root': 'sigma_h', 'sense': None},
                'order': 2,
                'pole': {
                    'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                    'kind': 'plane_normal'
                },
                'symbol': 'sigma_h'
            },
            {
                'angle': [1, 7],
                'class_id': 'S7',
                'class_label': 'S_7',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-5, 14]}},
                'index': 8,
                'inverse': 13,
                'matrix': [
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'S_7^+', 'root': 'S_7', 'sense': '+'},
                'order': 14,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'S_7'
            },
            {
                'angle': [2, 7],
                'class_id': 'S79',
                'class_label': 'S_7^9',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-3, 14]}},
                'index': 9,
                'inverse': 12,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'S_7^9+', 'root': 'S_7^9', 'sense': '+'},
                'order': 14,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'S_7^9'
            },
            {
                'angle': [3, 7],
                'class_id': 'S73',
                'class_label': 'S_7^3',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [-1, 14]}},
                'index': 10,
                'inverse': 11,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'S_7^3+', 'root': 'S_7^3', 'sense': '+'},
                'order': 14,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'S_7^3'
            },
            {
                'angle': [4, 7],
                'class_id': 'S711',
                'class_label': 'S_7^11',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [1, 14]}},
                'index': 11,
                'inverse': 10,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'S_7^11-', 'root': 'S_7^11', 'sense': '-'},
                'order': 14,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'S_7^11'
            },
            {
                'angle': [5, 7],
                'class_id': 'S75',
                'class_label': 'S_7^5',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [3, 14]}},
                'index': 12,
                'inverse': 9,
                'matrix': [
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'S_7^5-', 'root': 'S_7^5', 'sense': '-'},
                'order': 14,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'S_7^5'
            },
            {
                'angle': [6, 7],
                'class_id': 'S713',
                'class_label': 'S_7^13',
                'det': -1,
                'euler': {'alpha': {'turn': [0, 1]}, 'beta': {'turn': [0, 1]}, 'gamma': {'turn': [5, 14]}},
                'index': 13,
                'inverse': 8,
                'matrix': [
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    [Rational(0,1), Rational(0,1), Rational(-1,1)]
                ],
                'operation': {'axis_count': 1, 'axis_index': 1, 'name': 'S_7^13-', 'root': 'S_7^13', 'sense': '-'},
                'order': 14,
                'pole': {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                'symbol': 'S_7^13'
            }
        ],
        'multiplication_table': [
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
            [1, 2, 3, 4, 5, 6, 0, 8, 9, 10, 11, 12, 13, 7],
            [2, 3, 4, 5, 6, 0, 1, 9, 10, 11, 12, 13, 7, 8],
            [3, 4, 5, 6, 0, 1, 2, 10, 11, 12, 13, 7, 8, 9],
            [4, 5, 6, 0, 1, 2, 3, 11, 12, 13, 7, 8, 9, 10],
            [5, 6, 0, 1, 2, 3, 4, 12, 13, 7, 8, 9, 10, 11],
            [6, 0, 1, 2, 3, 4, 5, 13, 7, 8, 9, 10, 11, 12],
            [7, 8, 9, 10, 11, 12, 13, 0, 1, 2, 3, 4, 5, 6],
            [8, 9, 10, 11, 12, 13, 7, 1, 2, 3, 4, 5, 6, 0],
            [9, 10, 11, 12, 13, 7, 8, 2, 3, 4, 5, 6, 0, 1],
            [10, 11, 12, 13, 7, 8, 9, 3, 4, 5, 6, 0, 1, 2],
            [11, 12, 13, 7, 8, 9, 10, 4, 5, 6, 0, 1, 2, 3],
            [12, 13, 7, 8, 9, 10, 11, 5, 6, 0, 1, 2, 3, 4],
            [13, 7, 8, 9, 10, 11, 12, 6, 0, 1, 2, 3, 4, 5]
        ]
    },
    'fundamental_domain': {
        'cell': {
            'facets': [
                {
                    'angle': [1, 7],
                    'distance': (Rational(2,7)*exp(2*pi*I*Rational(1,28)) + Rational(-4,7)*exp(2*pi*I*Rational(3,28)) + Rational(6,7)*exp(2*pi*I*Rational(5,28)) + Rational(-1,7)*exp(2*pi*I*Rational(7,28)) + Rational(-4,7)*exp(2*pi*I*Rational(9,28)) + Rational(2,7)*exp(2*pi*I*Rational(11,28))),
                    'element': 1,
                    'inverse': 6,
                    'unit_axis': [Rational(0,1), Rational(0,1), Rational(1,1)]
                }
            ],
            'shape': 'slab',
            'vertices': []
        },
        'components': ['proper'],
        'harmonics': {
            'blocks': 'rotation/C7h#/subduction_basis',
            'count': [
                {'J': 0, 'harmonics': 1, 'invariants': 1, 'p': 1},
                {'J': 0, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 1, 'harmonics': 3, 'invariants': 1, 'p': 1},
                {'J': 1, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 2, 'harmonics': 5, 'invariants': 1, 'p': 1},
                {'J': 2, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 3, 'harmonics': 7, 'invariants': 1, 'p': 1},
                {'J': 3, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 4, 'harmonics': 9, 'invariants': 1, 'p': 1},
                {'J': 4, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 5, 'harmonics': 11, 'invariants': 1, 'p': 1},
                {'J': 5, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 6, 'harmonics': 13, 'invariants': 1, 'p': 1},
                {'J': 6, 'harmonics': 0, 'invariants': 0, 'p': -1},
                {'J': 7, 'harmonics': 15, 'invariants': 1, 'p': 1},
                {'J': 7, 'harmonics': 30, 'invariants': 2, 'p': -1},
                {'J': 8, 'harmonics': 17, 'invariants': 1, 'p': 1},
                {'J': 8, 'harmonics': 34, 'invariants': 2, 'p': -1},
                {'J': 9, 'harmonics': 19, 'invariants': 1, 'p': 1},
                {'J': 9, 'harmonics': 38, 'invariants': 2, 'p': -1},
                {'J': 10, 'harmonics': 21, 'invariants': 1, 'p': 1},
                {'J': 10, 'harmonics': 42, 'invariants': 2, 'p': -1}
            ],
            'determinant': 'App',
            'euler': 'rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler',
            'generating_function': {
                'denominator': [2, 2, 7, 7],
                'numerators': [
                    {
                        'coefficients': [1, 0, 3, 0, 0, 0, 0, 28, 0, -28, 0, 0, 0, 0, -1, 0, -3],
                        'irrep_id': 'Ap',
                        'parity': '(-1)^J'
                    },
                    {
                        'coefficients': [0, 3, 0, 1, 0, 0, 0, 0, 28, 0, -28, 0, 0, 0, 0, -3, 0, -1],
                        'irrep_id': 'App',
                        'parity': '-(-1)^J'
                    }
                ]
            },
            'norm': {
                'divisor': {'coefficient': 2, 'constant': 1, 'index_symbol': 'J'},
                'rule': 'the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)',
                'volume': 'rotation/C7h#/fundamental_domain/volumes/domain'
            },
            'rule': "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
            'trivial': 'Ap'
        },
        'space': {'lens': [14, 1], 'name': 'lens space'},
        'volumes': {
            'cell': {'coefficient': [8, 7], 'dimension': 3, 'pi_power': 2},
            'domain': {'coefficient': [8, 7], 'dimension': 3, 'pi_power': 2},
            'group': {'coefficient': [14, 1], 'dimension': 0, 'pi_power': 0},
            'o3': {'coefficient': [16, 1], 'dimension': 3, 'pi_power': 2}
        }
    },
    'fusion': {
        'identity': 'Ap',
        'irreps': [
            'Ap',
            '1E1p',
            '2E1p',
            '1E2p',
            '2E2p',
            '1E3p',
            '2E3p',
            'App',
            '1E1pp',
            '2E1pp',
            '1E2pp',
            '2E2pp',
            '1E3pp',
            '2E3pp'
        ],
        'kind': 'table',
        'n_irreps': 14,
        'products': [
            {
                'a': 'Ap',
                'antisymmetric': [],
                'b': 'Ap',
                'diagonal': True,
                'display': "A'",
                'symmetric': [{'irrep': 'Ap', 'mult': 1}],
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '1E1p',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '2E1p',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '1E2p',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '2E2p',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '1E3p',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '2E3p',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': 'App',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '1E1pp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '2E1pp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '1E2pp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '2E2pp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '1E3pp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': 'Ap',
                'b': '2E3pp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'antisymmetric': [],
                'b': '1E1p',
                'diagonal': True,
                'display': "1E_2'",
                'symmetric': [{'irrep': '1E2p', 'mult': 1}],
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '2E1p',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '1E2p',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '2E2p',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '1E3p',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '2E3p',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': 'App',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '1E1pp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '2E1pp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '1E2pp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '2E2pp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '1E3pp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': '1E1p',
                'b': '2E3pp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'antisymmetric': [],
                'b': '2E1p',
                'diagonal': True,
                'display': "2E_2'",
                'symmetric': [{'irrep': '2E2p', 'mult': 1}],
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '1E2p',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '2E2p',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '1E3p',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '2E3p',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': 'App',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '1E1pp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '2E1pp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '1E2pp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '2E2pp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '1E3pp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': '2E1p',
                'b': '2E3pp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'antisymmetric': [],
                'b': '1E2p',
                'diagonal': True,
                'display': "2E_3'",
                'symmetric': [{'irrep': '2E3p', 'mult': 1}],
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': '2E2p',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': '1E3p',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': '2E3p',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': 'App',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': '1E1pp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': '2E1pp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': '1E2pp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': '2E2pp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': '1E3pp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': '1E2p',
                'b': '2E3pp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'antisymmetric': [],
                'b': '2E2p',
                'diagonal': True,
                'display': "1E_3'",
                'symmetric': [{'irrep': '1E3p', 'mult': 1}],
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': '1E3p',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': '2E3p',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': 'App',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': '1E1pp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': '2E1pp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': '1E2pp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': '2E2pp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': '1E3pp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': '2E2p',
                'b': '2E3pp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'antisymmetric': [],
                'b': '1E3p',
                'diagonal': True,
                'display': "2E_1'",
                'symmetric': [{'irrep': '2E1p', 'mult': 1}],
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': '2E3p',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': 'App',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': '1E1pp',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': '2E1pp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': '1E2pp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': '2E2pp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': '1E3pp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': '1E3p',
                'b': '2E3pp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'antisymmetric': [],
                'b': '2E3p',
                'diagonal': True,
                'display': "1E_1'",
                'symmetric': [{'irrep': '1E1p', 'mult': 1}],
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': 'App',
                'diagonal': False,
                'display': "2E_3''",
                'terms': [{'irrep': '2E3pp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': '1E1pp',
                'diagonal': False,
                'display': "2E_2''",
                'terms': [{'irrep': '2E2pp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': '2E1pp',
                'diagonal': False,
                'display': "1E_3''",
                'terms': [{'irrep': '1E3pp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': '1E2pp',
                'diagonal': False,
                'display': "2E_1''",
                'terms': [{'irrep': '2E1pp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': '2E2pp',
                'diagonal': False,
                'display': "1E_2''",
                'terms': [{'irrep': '1E2pp', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': '1E3pp',
                'diagonal': False,
                'display': "A''",
                'terms': [{'irrep': 'App', 'mult': 1}]
            },
            {
                'a': '2E3p',
                'b': '2E3pp',
                'diagonal': False,
                'display': "1E_1''",
                'terms': [{'irrep': '1E1pp', 'mult': 1}]
            },
            {
                'a': 'App',
                'antisymmetric': [],
                'b': 'App',
                'diagonal': True,
                'display': "A'",
                'symmetric': [{'irrep': 'Ap', 'mult': 1}],
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': '1E1pp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': '2E1pp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': '1E2pp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': '2E2pp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': '1E3pp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': 'App',
                'b': '2E3pp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'antisymmetric': [],
                'b': '1E1pp',
                'diagonal': True,
                'display': "1E_2'",
                'symmetric': [{'irrep': '1E2p', 'mult': 1}],
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': '2E1pp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': '1E2pp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': '2E2pp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': '1E3pp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': '1E1pp',
                'b': '2E3pp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'antisymmetric': [],
                'b': '2E1pp',
                'diagonal': True,
                'display': "2E_2'",
                'symmetric': [{'irrep': '2E2p', 'mult': 1}],
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': '1E2pp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': '2E2pp',
                'diagonal': False,
                'display': "2E_3'",
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': '1E3pp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': '2E1pp',
                'b': '2E3pp',
                'diagonal': False,
                'display': "1E_3'",
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'antisymmetric': [],
                'b': '1E2pp',
                'diagonal': True,
                'display': "2E_3'",
                'symmetric': [{'irrep': '2E3p', 'mult': 1}],
                'terms': [{'irrep': '2E3p', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': '2E2pp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': '1E3pp',
                'diagonal': False,
                'display': "2E_2'",
                'terms': [{'irrep': '2E2p', 'mult': 1}]
            },
            {
                'a': '1E2pp',
                'b': '2E3pp',
                'diagonal': False,
                'display': "2E_1'",
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'antisymmetric': [],
                'b': '2E2pp',
                'diagonal': True,
                'display': "1E_3'",
                'symmetric': [{'irrep': '1E3p', 'mult': 1}],
                'terms': [{'irrep': '1E3p', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': '1E3pp',
                'diagonal': False,
                'display': "1E_1'",
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            },
            {
                'a': '2E2pp',
                'b': '2E3pp',
                'diagonal': False,
                'display': "1E_2'",
                'terms': [{'irrep': '1E2p', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'antisymmetric': [],
                'b': '1E3pp',
                'diagonal': True,
                'display': "2E_1'",
                'symmetric': [{'irrep': '2E1p', 'mult': 1}],
                'terms': [{'irrep': '2E1p', 'mult': 1}]
            },
            {
                'a': '1E3pp',
                'b': '2E3pp',
                'diagonal': False,
                'display': "A'",
                'terms': [{'irrep': 'Ap', 'mult': 1}]
            },
            {
                'a': '2E3pp',
                'antisymmetric': [],
                'b': '2E3pp',
                'diagonal': True,
                'display': "1E_1'",
                'symmetric': [{'irrep': '1E1p', 'mult': 1}],
                'terms': [{'irrep': '1E1p', 'mult': 1}]
            }
        ]
    },
    'group': {
        'abstract_type': 'Z_14',
        'allowed_properties': [
            {
                'jahn': 'eV',
                'properties': [
                    'ferroaxial order',
                    'the antisymmetric parts of the Seebeck and Peltier tensors'
                ],
                'spaces': ['axial-1']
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
        'altmann_T': 65,
        'automorphisms': {
            'class_orbits': [
                ['E'],
                ['C7', 'C72', 'C73', 'C74', 'C75', 'C76'],
                ['sh'],
                ['S7', 'S79', 'S73', 'S711', 'S75', 'S713']
            ],
            'induced_class_orbits': [
                ['E'],
                ['C7', 'C76'],
                ['C72', 'C75'],
                ['C73', 'C74'],
                ['sh'],
                ['S7', 'S713'],
                ['S79', 'S75'],
                ['S73', 'S711']
            ],
            'induced_irrep_orbits': [
                ['Ap'],
                ['1E1p', '2E1p'],
                ['1E2p', '2E2p'],
                ['1E3p', '2E3p'],
                ['App'],
                ['1E1pp', '2E1pp'],
                ['1E2pp', '2E2pp'],
                ['1E3pp', '2E3pp']
            ],
            'induced_order': 2,
            'inner_order': 1,
            'irrep_orbits': [
                ['Ap'],
                ['1E1p', '2E1p', '1E2p', '2E2p', '1E3p', '2E3p'],
                ['App'],
                ['1E1pp', '2E1pp', '1E2pp', '2E2pp', '1E3pp', '2E3pp']
            ],
            'order': 6,
            'outer_order': 6
        },
        'center': {'index': 1, 'node': 'n03', 'o3_class': 'C7h', 'order': 14, 'schoenflies': 'C_7h'},
        'centralizer': {'normalizer_index': 2, 'schoenflies': 'C_infh'},
        'commutator_subgroup': {'index': 14, 'node': 'n00', 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'},
        'contains_inversion': False,
        'contains_sigma_h': True,
        'conway_smith': 'CC(14)',
        'crystal_family': {'reason': 'not-defined-for-family', 'value': None},
        'crystal_system': {'reason': 'not-defined-for-family', 'value': None},
        'crystallographic': False,
        'determinant_character': 'App',
        'family': {'N': 7, 'name': 'Cnh'},
        'gap_smallgroup_id': [14, 2],
        'hermann_mauguin': '-14',
        'hk': {'H': 'C_14', 'K': 'C_7'},
        'ihrig_golubitsky': 'Z_14^-',
        'lattices': {'reason': 'not-defined-for-family', 'value': None},
        'laue_class': {'index': 2, 'schoenflies': 'C_14h'},
        'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'D_infh'},
        'o3_conjugates': [],
        'olive': 'Z_14^-',
        'orbifold': '7*',
        'order': 14,
        'polar': False,
        'principal_axis': [0, 0, 1],
        'product_form': {
            'count': {'direct': 1, 'semidirect': 0},
            'decomposable': True,
            'direct': [
                {
                    'H': {
                        'class_ids': ['C7', 'C72', 'C73', 'C74', 'C75', 'C76', 'E'],
                        'class_size': 1,
                        'node': 'n02',
                        'o3_class': 'C7',
                        'order': 7,
                        'schoenflies': 'C_7'
                    },
                    'K': {
                        'class_ids': ['E', 'sh'],
                        'class_size': 1,
                        'node': 'n01',
                        'o3_class': 'C1v',
                        'order': 2,
                        'schoenflies': 'C_s'
                    },
                    'symbol': 'C_7 x C_s'
                }
            ],
            'rotation_subgroup': {
                'improper_complements': [{'kind': 'direct', 'node': 'n01', 'o3_class': 'C1v', 'schoenflies': 'C_s'}],
                'index': 2,
                'node': 'n02',
                'o3_class': 'C7',
                'schoenflies': 'C_7'
            },
            'semidirect': []
        },
        'rotation_subgroup': 'C_7',
        'schoenflies': 'C_7h',
        'schur_multiplier': {'invariants': [], 'order': 1, 'other_classes': 0, 'spinor_class': 'trivial'},
        'symmetry_number': 7,
        'type': 'III'
    },
    'invariants': {
        'hilbert_series': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]},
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
                'degree': 7,
                'generator': True,
                'poly': {
                    '1,6,0': Rational(-7,1),
                    '3,4,0': Rational(35,1),
                    '5,2,0': Rational(-21,1),
                    '7,0,0': Rational(1,1)
                },
                'primary': True
            },
            {
                'degree': 7,
                'generator': True,
                'poly': {
                    '0,7,0': Rational(-1,1),
                    '2,5,0': Rational(21,1),
                    '4,3,0': Rational(-35,1),
                    '6,1,0': Rational(7,1)
                },
                'primary': False
            }
        ],
        'vector_pairs': [
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 3},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 6},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 9},
                    {'a': 2, 'b': 1, 'count': 0},
                    {'a': 2, 'b': 2, 'count': 8},
                    {'a': 2, 'b': 3, 'count': 0},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 6},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 16},
                    {'a': 4, 'b': 1, 'count': 0},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 9}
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
                    {'a': 1, 'b': 2, 'basis': []},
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
                            {
                                '0,1,0;1,2,0': Rational(-1,1),
                                '0,1,0;3,0,0': Rational(-1,1),
                                '1,0,0;0,3,0': Rational(1,1),
                                '1,0,0;2,1,0': Rational(1,1)
                            },
                            {'0,1,0;0,1,2': Rational(1,1), '1,0,0;1,0,2': Rational(1,1)},
                            {'0,1,0;1,0,2': Rational(-1,1), '1,0,0;0,1,2': Rational(1,1)},
                            {'0,0,1;0,2,1': Rational(1,1), '0,0,1;2,0,1': Rational(1,1)},
                            {'0,0,1;0,0,3': Rational(1,1)}
                        ]
                    },
                    {'a': 2, 'b': 1, 'basis': []},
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
                                '0,2,0;1,1,0': Rational(-1,1),
                                '1,1,0;0,2,0': Rational(1,1),
                                '1,1,0;2,0,0': Rational(-1,1),
                                '2,0,0;1,1,0': Rational(1,1)
                            },
                            {
                                '0,2,0;2,0,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(-2,1),
                                '2,0,0;0,2,0': Rational(1,1)
                            },
                            {'0,2,0;0,0,2': Rational(1,1), '2,0,0;0,0,2': Rational(1,1)},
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
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(1,1),
                                '2,1,0;0,1,0': Rational(1,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {
                                '0,3,0;1,0,0': Rational(-1,1),
                                '1,2,0;0,1,0': Rational(1,1),
                                '2,1,0;1,0,0': Rational(-1,1),
                                '3,0,0;0,1,0': Rational(1,1)
                            },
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
                    {'a': 1, 'b': 1, 'count': 0},
                    {'a': 1, 'b': 2, 'count': 0},
                    {'a': 1, 'b': 3, 'count': 0},
                    {'a': 1, 'b': 4, 'count': 0},
                    {'a': 1, 'b': 5, 'count': 0},
                    {'a': 2, 'b': 1, 'count': 4},
                    {'a': 2, 'b': 2, 'count': 8},
                    {'a': 2, 'b': 3, 'count': 10},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 0},
                    {'a': 3, 'b': 2, 'count': 0},
                    {'a': 3, 'b': 3, 'count': 0},
                    {'a': 4, 'b': 1, 'count': 7},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 0}
                ],
                'kinds': ['polar', 'axial'],
                'polynomials': [
                    {'a': 1, 'b': 1, 'basis': []},
                    {'a': 1, 'b': 2, 'basis': []},
                    {'a': 1, 'b': 3, 'basis': []},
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
                            {
                                '0,2,0;0,2,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(2,1),
                                '2,0,0;2,0,0': Rational(1,1)
                            },
                            {
                                '0,2,0;1,1,0': Rational(-1,1),
                                '1,1,0;0,2,0': Rational(1,1),
                                '1,1,0;2,0,0': Rational(-1,1),
                                '2,0,0;1,1,0': Rational(1,1)
                            },
                            {
                                '0,2,0;2,0,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(-2,1),
                                '2,0,0;0,2,0': Rational(1,1)
                            },
                            {'0,2,0;0,0,2': Rational(1,1), '2,0,0;0,0,2': Rational(1,1)},
                            {'0,1,1;0,1,1': Rational(1,1), '1,0,1;1,0,1': Rational(1,1)},
                            {'0,1,1;1,0,1': Rational(-1,1), '1,0,1;0,1,1': Rational(1,1)},
                            {'0,0,2;0,2,0': Rational(1,1), '0,0,2;2,0,0': Rational(1,1)},
                            {'0,0,2;0,0,2': Rational(1,1)}
                        ]
                    },
                    {'a': 3, 'b': 1, 'basis': []}
                ]
            },
            {
                'counts': [
                    {'a': 1, 'b': 1, 'count': 3},
                    {'a': 1, 'b': 2, 'count': 4},
                    {'a': 1, 'b': 3, 'count': 6},
                    {'a': 1, 'b': 4, 'count': 7},
                    {'a': 1, 'b': 5, 'count': 9},
                    {'a': 2, 'b': 1, 'count': 4},
                    {'a': 2, 'b': 2, 'count': 8},
                    {'a': 2, 'b': 3, 'count': 10},
                    {'a': 2, 'b': 4, 'count': 14},
                    {'a': 3, 'b': 1, 'count': 6},
                    {'a': 3, 'b': 2, 'count': 10},
                    {'a': 3, 'b': 3, 'count': 16},
                    {'a': 4, 'b': 1, 'count': 7},
                    {'a': 4, 'b': 2, 'count': 14},
                    {'a': 5, 'b': 1, 'count': 9}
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
                            {
                                '0,1,0;0,3,0': Rational(1,1),
                                '0,1,0;2,1,0': Rational(1,1),
                                '1,0,0;1,2,0': Rational(1,1),
                                '1,0,0;3,0,0': Rational(1,1)
                            },
                            {
                                '0,1,0;1,2,0': Rational(-1,1),
                                '0,1,0;3,0,0': Rational(-1,1),
                                '1,0,0;0,3,0': Rational(1,1),
                                '1,0,0;2,1,0': Rational(1,1)
                            },
                            {'0,1,0;0,1,2': Rational(1,1), '1,0,0;1,0,2': Rational(1,1)},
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
                            {
                                '0,2,0;0,2,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(2,1),
                                '2,0,0;2,0,0': Rational(1,1)
                            },
                            {
                                '0,2,0;1,1,0': Rational(-1,1),
                                '1,1,0;0,2,0': Rational(1,1),
                                '1,1,0;2,0,0': Rational(-1,1),
                                '2,0,0;1,1,0': Rational(1,1)
                            },
                            {
                                '0,2,0;2,0,0': Rational(1,1),
                                '1,1,0;1,1,0': Rational(-2,1),
                                '2,0,0;0,2,0': Rational(1,1)
                            },
                            {'0,2,0;0,0,2': Rational(1,1), '2,0,0;0,0,2': Rational(1,1)},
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
                            {
                                '0,3,0;0,1,0': Rational(1,1),
                                '1,2,0;1,0,0': Rational(1,1),
                                '2,1,0;0,1,0': Rational(1,1),
                                '3,0,0;1,0,0': Rational(1,1)
                            },
                            {
                                '0,3,0;1,0,0': Rational(-1,1),
                                '1,2,0;0,1,0': Rational(1,1),
                                '2,1,0;1,0,0': Rational(-1,1),
                                '3,0,0;0,1,0': Rational(1,1)
                            },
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
        'file': 'data/level_couplings/C7h.json.gz',
        'levels': [
            {
                'dimension': 1,
                'level': 'Ap',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '1E1p',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '2E1p',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '1E2p',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '2E2p',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '1E3p',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '2E3p',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': 'App',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '1E1pp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '2E1pp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '1E2pp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '2E2pp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '1E3pp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 1,
                'level': '2E3pp',
                'operators': {'terms': [{'irrep': 'Ap', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 1, 0, 0, 0, 0, 0, 0, 1]},
                    'polar': {'denominator': [2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
                }
            },
            {
                'dimension': 3,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ap', 'multiplicity': 3},
                        {'irrep': '1E2p', 'multiplicity': 1},
                        {'irrep': '1E1pp', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 7,
                    'splits_first_order': {'axial': [1], 'polar': [0, 2]}
                },
                'rows': {'axial': {'count': [0, 7, 0, 9, 0]}, 'polar': {'count': [3, 0, 9, 0, 9]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 7, 0, 2, 0, 0, 6, 0, 3]},
                    'polar': {'denominator': [2, 7], 'numerator': [3, 0, 6, 0, 0, 2, 0, 7]}
                }
            },
            {
                'dimension': 5,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'Ap', 'multiplicity': 5},
                        {'irrep': '1E2p', 'multiplicity': 3},
                        {'irrep': '1E3p', 'multiplicity': 1},
                        {'irrep': '1E1pp', 'multiplicity': 4},
                        {'irrep': '1E3pp', 'multiplicity': 2}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 13,
                    'splits_first_order': {'axial': [1], 'polar': [0, 2]}
                },
                'rows': {'axial': {'count': [0, 13, 0, 23, 6]}, 'polar': {'count': [5, 0, 19, 2, 25]}},
                'series': {
                    'axial': {'denominator': [2, 7], 'numerator': [0, 13, 0, 10, 6, 2, 14, 0, 5]},
                    'polar': {'denominator': [2, 7], 'numerator': [5, 0, 14, 2, 6, 10, 0, 13]}
                }
            }
        ]
    },
    'orbifold': {
        'area': [2, 7],
        'cone_points': [
            {
                'direction': [Rational(0,1), Rational(0,1), Rational(1,1)],
                'orbit': 2,
                'order': 7,
                'stabilizer_node': 'n02',
                'vertex': 0
            }
        ],
        'cross_cap': False,
        'euler_characteristic': [1, 7],
        'generic': {'orbit': 0, 'stabilizer_node': 'n00'},
        'mirror': {'arcs': [{'orbit': 1, 'side': 1, 'stabilizer_node': 'n01'}], 'corners': []},
        'orientable': False,
        'orientation_space': {
            'base': 'rotation/C7#/orbifold',
            'seifert': {
                'b': -2,
                'base_orientable': True,
                'euler_number': [2, 7],
                'fibers': [
                    {'alpha': 7, 'beta': 6, 'cone_point': 0},
                    {'alpha': 7, 'beta': 6, 'cone_point': 1}
                ],
                'first_homology_order': 14,
                'genus': 0
            },
            'sheets': 2
        },
        'presentation': {
            'generators': [{'element': 1, 'side': 0}, {'element': 7, 'side': 1}],
            'relators': [
                {'power': 2, 'side': 1, 'word': [[1, 1]]},
                {'power': 7, 'vertex_class': 0, 'word': [[0, -1]]},
                {'power': 1, 'vertex_class': 1, 'word': [[1, 1], [0, 1], [1, 1], [0, -1]]}
            ]
        },
        'region': {
            'angles': [[2, 7], [1, 2], [1, 2]],
            'contains': {
                'direction': [
                    (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(10,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                    (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(10,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                    Rational(4,1)
                ],
                'element': 6
            },
            'sides': [
                {
                    'element': 1,
                    'from': 0,
                    'kind': 'glued',
                    'normal': [Rational(0,1), Rational(1,1), Rational(0,1)],
                    'partner': 2,
                    'sense': 'reversed',
                    'to': 1
                },
                {
                    'element': 7,
                    'from': 1,
                    'kind': 'mirror',
                    'normal': [Rational(0,1), Rational(0,1), Rational(1,1)],
                    'partner': 1,
                    'sense': 'same',
                    'to': 2
                },
                {
                    'element': 6,
                    'from': 2,
                    'kind': 'glued',
                    'normal': [
                        (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,2) + Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        Rational(0,1)
                    ],
                    'partner': 0,
                    'sense': 'reversed',
                    'to': 0
                }
            ],
            'vertex_classes': [
                {'angle_sum': [2, 7], 'order': 7, 'stratum': 'cone point', 'vertices': [0]},
                {'angle_sum': [1, 1], 'order': 1, 'stratum': 'mirror arc', 'vertices': [1, 2]}
            ],
            'vertices': [
                [Rational(0,1), Rational(0,1), Rational(1,1)],
                [Rational(1,1), Rational(0,1), Rational(0,1)],
                [
                    (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                    (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                    Rational(0,1)
                ]
            ]
        },
        'surface': 'disk',
        'symbol': 'rotation/C7h#/group/orbifold'
    },
    'permutation_representations': {
        'actions': [
            {
                'class_cycle_types': [
                    [[1, 14]],
                    [[7, 2]],
                    [[7, 2]],
                    [[7, 2]],
                    [[7, 2]],
                    [[7, 2]],
                    [[7, 2]],
                    [[2, 7]],
                    [[14, 1]],
                    [[14, 1]],
                    [[14, 1]],
                    [[14, 1]],
                    [[14, 1]],
                    [[14, 1]]
                ],
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                'degree': 14,
                'fixed_dimension': 3,
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                    [1, 2, 3, 4, 5, 6, 0, 8, 9, 10, 11, 12, 13, 7],
                    [2, 3, 4, 5, 6, 0, 1, 9, 10, 11, 12, 13, 7, 8],
                    [3, 4, 5, 6, 0, 1, 2, 10, 11, 12, 13, 7, 8, 9],
                    [4, 5, 6, 0, 1, 2, 3, 11, 12, 13, 7, 8, 9, 10],
                    [5, 6, 0, 1, 2, 3, 4, 12, 13, 7, 8, 9, 10, 11],
                    [6, 0, 1, 2, 3, 4, 5, 13, 7, 8, 9, 10, 11, 12],
                    [7, 8, 9, 10, 11, 12, 13, 0, 1, 2, 3, 4, 5, 6],
                    [8, 9, 10, 11, 12, 13, 7, 1, 2, 3, 4, 5, 6, 0],
                    [9, 10, 11, 12, 13, 7, 8, 2, 3, 4, 5, 6, 0, 1],
                    [10, 11, 12, 13, 7, 8, 9, 3, 4, 5, 6, 0, 1, 2],
                    [11, 12, 13, 7, 8, 9, 10, 4, 5, 6, 0, 1, 2, 3],
                    [12, 13, 7, 8, 9, 10, 11, 5, 6, 0, 1, 2, 3, 4],
                    [13, 7, 8, 9, 10, 11, 12, 6, 0, 1, 2, 3, 4, 5]
                ],
                'seed': [Rational(1,1), Rational(2,1), Rational(4,1)],
                'shape': 'prism',
                'subgroup_node': 'n00',
                'uniform_shapes': ['prism']
            },
            {
                'class_cycle_types': [
                    [[1, 7]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[1, 7]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]]
                ],
                'cosets': [0, 1, 2, 3, 4, 5, 6],
                'degree': 7,
                'fixed_dimension': 2,
                'images': [
                    [0, 1, 2, 3, 4, 5, 6],
                    [1, 2, 3, 4, 5, 6, 0],
                    [2, 3, 4, 5, 6, 0, 1],
                    [3, 4, 5, 6, 0, 1, 2],
                    [4, 5, 6, 0, 1, 2, 3],
                    [5, 6, 0, 1, 2, 3, 4],
                    [6, 0, 1, 2, 3, 4, 5],
                    [0, 1, 2, 3, 4, 5, 6],
                    [1, 2, 3, 4, 5, 6, 0],
                    [2, 3, 4, 5, 6, 0, 1],
                    [3, 4, 5, 6, 0, 1, 2],
                    [4, 5, 6, 0, 1, 2, 3],
                    [5, 6, 0, 1, 2, 3, 4],
                    [6, 0, 1, 2, 3, 4, 5]
                ],
                'seed': [Rational(1,1), Rational(2,1), Rational(0,1)],
                'shape': 'regular polygon',
                'subgroup_node': 'n01',
                'uniform_shapes': ['regular polygon']
            },
            {
                'class_cycle_types': [
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]]
                ],
                'cosets': [0, 7],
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
                'class_cycle_types': [
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]]
                ],
                'cosets': [0],
                'degree': 1,
                'fixed_dimension': 0,
                'images': [[0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0]],
                'seed': [Rational(0,1), Rational(0,1), Rational(0,1)],
                'shape': 'point',
                'subgroup_node': 'n03',
                'uniform_shapes': []
            }
        ],
        'figures': [
            {
                'class_cycle_types': [
                    [[1, 14]],
                    [[7, 2]],
                    [[7, 2]],
                    [[7, 2]],
                    [[7, 2]],
                    [[7, 2]],
                    [[7, 2]],
                    [[2, 7]],
                    [[14, 1]],
                    [[14, 1]],
                    [[14, 1]],
                    [[14, 1]],
                    [[14, 1]],
                    [[14, 1]]
                ],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                'degree': 14,
                'figure': {
                    'kind': 'point',
                    'orbit': 0,
                    'vector': [Rational(1,1), Rational(2,1), Rational(4,1)]
                },
                'hands': [[0, 1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12, 13]],
                'images': [
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                    [1, 2, 3, 4, 5, 6, 0, 8, 9, 10, 11, 12, 13, 7],
                    [2, 3, 4, 5, 6, 0, 1, 9, 10, 11, 12, 13, 7, 8],
                    [3, 4, 5, 6, 0, 1, 2, 10, 11, 12, 13, 7, 8, 9],
                    [4, 5, 6, 0, 1, 2, 3, 11, 12, 13, 7, 8, 9, 10],
                    [5, 6, 0, 1, 2, 3, 4, 12, 13, 7, 8, 9, 10, 11],
                    [6, 0, 1, 2, 3, 4, 5, 13, 7, 8, 9, 10, 11, 12],
                    [7, 8, 9, 10, 11, 12, 13, 0, 1, 2, 3, 4, 5, 6],
                    [8, 9, 10, 11, 12, 13, 7, 1, 2, 3, 4, 5, 6, 0],
                    [9, 10, 11, 12, 13, 7, 8, 2, 3, 4, 5, 6, 0, 1],
                    [10, 11, 12, 13, 7, 8, 9, 3, 4, 5, 6, 0, 1, 2],
                    [11, 12, 13, 7, 8, 9, 10, 4, 5, 6, 0, 1, 2, 3],
                    [12, 13, 7, 8, 9, 10, 11, 5, 6, 0, 1, 2, 3, 4],
                    [13, 7, 8, 9, 10, 11, 12, 6, 0, 1, 2, 3, 4, 5]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {
                        'copy': 1,
                        'cos': (Rational(9,14) + Rational(-5,42)*exp(2*pi*I*Rational(2,7)) + Rational(-5,42)*exp(2*pi*I*Rational(3,7)) + Rational(-5,42)*exp(2*pi*I*Rational(4,7)) + Rational(-5,42)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {
                        'copy': 2,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(2,7)) + Rational(5,42)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {
                        'copy': 3,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(3,7)) + Rational(5,42)*exp(2*pi*I*Rational(4,7))),
                        'size': 1
                    },
                    {
                        'copy': 4,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(3,7)) + Rational(5,42)*exp(2*pi*I*Rational(4,7))),
                        'size': 1
                    },
                    {
                        'copy': 5,
                        'cos': (Rational(16,21) + Rational(5,42)*exp(2*pi*I*Rational(2,7)) + Rational(5,42)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {
                        'copy': 6,
                        'cos': (Rational(9,14) + Rational(-5,42)*exp(2*pi*I*Rational(2,7)) + Rational(-5,42)*exp(2*pi*I*Rational(3,7)) + Rational(-5,42)*exp(2*pi*I*Rational(4,7)) + Rational(-5,42)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {'copy': 7, 'cos': Rational(-11,21), 'size': 1},
                    {
                        'copy': 8,
                        'cos': (Rational(-37,42) + Rational(-5,42)*exp(2*pi*I*Rational(2,7)) + Rational(-5,42)*exp(2*pi*I*Rational(3,7)) + Rational(-5,42)*exp(2*pi*I*Rational(4,7)) + Rational(-5,42)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {
                        'copy': 9,
                        'cos': (Rational(-16,21) + Rational(5,42)*exp(2*pi*I*Rational(2,7)) + Rational(5,42)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {
                        'copy': 10,
                        'cos': (Rational(-16,21) + Rational(5,42)*exp(2*pi*I*Rational(3,7)) + Rational(5,42)*exp(2*pi*I*Rational(4,7))),
                        'size': 1
                    },
                    {
                        'copy': 11,
                        'cos': (Rational(-16,21) + Rational(5,42)*exp(2*pi*I*Rational(3,7)) + Rational(5,42)*exp(2*pi*I*Rational(4,7))),
                        'size': 1
                    },
                    {
                        'copy': 12,
                        'cos': (Rational(-16,21) + Rational(5,42)*exp(2*pi*I*Rational(2,7)) + Rational(5,42)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {
                        'copy': 13,
                        'cos': (Rational(-37,42) + Rational(-5,42)*exp(2*pi*I*Rational(2,7)) + Rational(-5,42)*exp(2*pi*I*Rational(3,7)) + Rational(-5,42)*exp(2*pi*I*Rational(4,7)) + Rational(-5,42)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    }
                ],
                'rank': 14,
                'site_node': 'n00',
                'subgroup_node': 'n00',
                'vertex_shape': {'reason': 'not-a-named-shape', 'value': None},
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(4,1)],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(10,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(10,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(-2,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(6,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(8,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(6,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(8,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(6,28)) + Rational(-1,2)*exp(2*pi*I*Rational(8,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(10,28))),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(6,28)) + Rational(-1,1)*exp(2*pi*I*Rational(8,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(10,28))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(6,28)) + Rational(-1,2)*exp(2*pi*I*Rational(8,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(10,28))),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(6,28)) + Rational(-1,1)*exp(2*pi*I*Rational(8,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(10,28))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(2,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(6,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(8,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(6,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(8,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(4,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(10,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(10,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(4,1)
                    ],
                    [Rational(1,1), Rational(2,1), Rational(-4,1)],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(10,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(10,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(-2,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(6,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(8,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(6,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(8,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(6,28)) + Rational(-1,2)*exp(2*pi*I*Rational(8,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(10,28))),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(6,28)) + Rational(-1,1)*exp(2*pi*I*Rational(8,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(10,28))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(6,28)) + Rational(-1,2)*exp(2*pi*I*Rational(8,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(10,28))),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(6,28)) + Rational(-1,1)*exp(2*pi*I*Rational(8,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(10,28))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(2,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(6,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(8,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(6,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(8,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(-4,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(10,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(10,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(-4,1)
                    ]
                ]
            },
            {
                'class_cycle_types': [
                    [[1, 7]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[1, 7]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]],
                    [[7, 1]]
                ],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1], [2], [3], [4], [5], [6]],
                'copies_per_vertex': 1,
                'cosets': [0, 1, 2, 3, 4, 5, 6],
                'degree': 7,
                'figure': {
                    'kind': 'point',
                    'orbit': 1,
                    'vector': [Rational(1,1), Rational(2,1), Rational(0,1)]
                },
                'hands': {'reason': 'one-class-under-the-rotations', 'value': None},
                'images': [
                    [0, 1, 2, 3, 4, 5, 6],
                    [1, 2, 3, 4, 5, 6, 0],
                    [2, 3, 4, 5, 6, 0, 1],
                    [3, 4, 5, 6, 0, 1, 2],
                    [4, 5, 6, 0, 1, 2, 3],
                    [5, 6, 0, 1, 2, 3, 4],
                    [6, 0, 1, 2, 3, 4, 5],
                    [0, 1, 2, 3, 4, 5, 6],
                    [1, 2, 3, 4, 5, 6, 0],
                    [2, 3, 4, 5, 6, 0, 1],
                    [3, 4, 5, 6, 0, 1, 2],
                    [4, 5, 6, 0, 1, 2, 3],
                    [5, 6, 0, 1, 2, 3, 4],
                    [6, 0, 1, 2, 3, 4, 5]
                ],
                'pair_classes': [
                    {'copy': 0, 'cos': Rational(1,1), 'size': 1},
                    {
                        'copy': 1,
                        'cos': (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {
                        'copy': 2,
                        'cos': (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {
                        'copy': 3,
                        'cos': (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        'size': 1
                    },
                    {
                        'copy': 4,
                        'cos': (Rational(1,2)*exp(2*pi*I*Rational(3,7)) + Rational(1,2)*exp(2*pi*I*Rational(4,7))),
                        'size': 1
                    },
                    {
                        'copy': 5,
                        'cos': (Rational(1,2)*exp(2*pi*I*Rational(2,7)) + Rational(1,2)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    },
                    {
                        'copy': 6,
                        'cos': (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(2,7)) + Rational(-1,2)*exp(2*pi*I*Rational(3,7)) + Rational(-1,2)*exp(2*pi*I*Rational(4,7)) + Rational(-1,2)*exp(2*pi*I*Rational(5,7))),
                        'size': 1
                    }
                ],
                'rank': 7,
                'site_node': 'n01',
                'subgroup_node': 'n01',
                'vertex_shape': 'regular polygon',
                'vertices': [
                    [Rational(1,1), Rational(2,1), Rational(0,1)],
                    [
                        (Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(10,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(10,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-2,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(6,28)) + Rational(1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(8,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(1,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(6,28)) + Rational(-1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(8,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(-1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(6,28)) + Rational(-1,2)*exp(2*pi*I*Rational(8,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(10,28))),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,28)) + Rational(1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(6,28)) + Rational(-1,1)*exp(2*pi*I*Rational(8,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(10,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(-1,2) + Rational(-1,2)*exp(2*pi*I*Rational(4,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(1,2)*exp(2*pi*I*Rational(6,28)) + Rational(-1,2)*exp(2*pi*I*Rational(8,28)) + Rational(-1,1)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(10,28))),
                        (Rational(-1,1) + Rational(-1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(1,1)*exp(2*pi*I*Rational(6,28)) + Rational(-1,1)*exp(2*pi*I*Rational(8,28)) + Rational(1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,1)*exp(2*pi*I*Rational(10,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(2,1)*exp(2*pi*I*Rational(1,28)) + Rational(-1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(5,28)) + Rational(-1,2)*exp(2*pi*I*Rational(6,28)) + Rational(-1,1)*exp(2*pi*I*Rational(7,28)) + Rational(1,2)*exp(2*pi*I*Rational(8,28)) + Rational(1,1)*exp(2*pi*I*Rational(9,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,1)*exp(2*pi*I*Rational(1,28)) + Rational(1,2)*exp(2*pi*I*Rational(3,28)) + Rational(-1,2)*exp(2*pi*I*Rational(5,28)) + Rational(-1,1)*exp(2*pi*I*Rational(6,28)) + Rational(1,2)*exp(2*pi*I*Rational(7,28)) + Rational(1,1)*exp(2*pi*I*Rational(8,28)) + Rational(-1,2)*exp(2*pi*I*Rational(9,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ],
                    [
                        (Rational(1,1)*exp(2*pi*I*Rational(3,28)) + Rational(1,2)*exp(2*pi*I*Rational(4,28)) + Rational(-1,2)*exp(2*pi*I*Rational(10,28)) + Rational(-1,1)*exp(2*pi*I*Rational(11,28))),
                        (Rational(-1,2)*exp(2*pi*I*Rational(3,28)) + Rational(1,1)*exp(2*pi*I*Rational(4,28)) + Rational(-1,1)*exp(2*pi*I*Rational(10,28)) + Rational(1,2)*exp(2*pi*I*Rational(11,28))),
                        Rational(0,1)
                    ]
                ]
            },
            {
                'class_cycle_types': [
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[1, 2]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]],
                    [[2, 1]]
                ],
                'compound': {'reason': 'not-a-regular-compound', 'value': None},
                'copies': [[0], [1]],
                'copies_per_vertex': 1,
                'cosets': [0, 7],
                'degree': 2,
                'figure': {
                    'kind': 'point',
                    'orbit': 2,
                    'vector': [Rational(0,1), Rational(0,1), Rational(1,1)]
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
                'class_cycle_types': [
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]],
                    [[1, 1]]
                ],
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
                'images': [[0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0]],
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
            'rows': [[14, 0, 0, 0], [7, 7, 0, 0], [2, 0, 2, 0], [1, 1, 1, 1]]
        }
    },
    'schema': 'point-group-atlas/group/1',
    'subduction_basis': {
        'allowed_m': {
            'modulus': 14,
            'residues': [
                {'even': [0], 'irrep': "A'", 'irrep_id': 'Ap', 'odd': [7]},
                {'even': [8], 'irrep': "1E_1'", 'irrep_id': '1E1p', 'odd': [1]},
                {'even': [6], 'irrep': "2E_1'", 'irrep_id': '2E1p', 'odd': [13]},
                {'even': [2], 'irrep': "1E_2'", 'irrep_id': '1E2p', 'odd': [9]},
                {'even': [12], 'irrep': "2E_2'", 'irrep_id': '2E2p', 'odd': [5]},
                {'even': [10], 'irrep': "1E_3'", 'irrep_id': '1E3p', 'odd': [3]},
                {'even': [4], 'irrep': "2E_3'", 'irrep_id': '2E3p', 'odd': [11]},
                {'even': [7], 'irrep': "A''", 'irrep_id': 'App', 'odd': [0]},
                {'even': [1], 'irrep': "1E_1''", 'irrep_id': '1E1pp', 'odd': [8]},
                {'even': [13], 'irrep': "2E_1''", 'irrep_id': '2E1pp', 'odd': [6]},
                {'even': [9], 'irrep': "1E_2''", 'irrep_id': '1E2pp', 'odd': [2]},
                {'even': [5], 'irrep': "2E_2''", 'irrep_id': '2E2pp', 'odd': [12]},
                {'even': [3], 'irrep': "1E_3''", 'irrep_id': '1E3pp', 'odd': [10]},
                {'even': [11], 'irrep': "2E_3''", 'irrep_id': '2E3pp', 'odd': [4]}
            ]
        },
        'closed_form': {
            'abelian_index': 1,
            'abelian_part': 'C_Nh',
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
                {'even': 'n_14(J,0)', 'irrep': "A'", 'irrep_id': 'Ap', 'odd': 'n_14(J,7)'},
                {'even': 'n_14(J,6)', 'irrep': "1E_1'", 'irrep_id': '1E1p', 'odd': 'n_14(J,1)'},
                {'even': 'n_14(J,6)', 'irrep': "2E_1'", 'irrep_id': '2E1p', 'odd': 'n_14(J,1)'},
                {'even': 'n_14(J,2)', 'irrep': "1E_2'", 'irrep_id': '1E2p', 'odd': 'n_14(J,5)'},
                {'even': 'n_14(J,2)', 'irrep': "2E_2'", 'irrep_id': '2E2p', 'odd': 'n_14(J,5)'},
                {'even': 'n_14(J,4)', 'irrep': "1E_3'", 'irrep_id': '1E3p', 'odd': 'n_14(J,3)'},
                {'even': 'n_14(J,4)', 'irrep': "2E_3'", 'irrep_id': '2E3p', 'odd': 'n_14(J,3)'},
                {'even': 'n_14(J,7)', 'irrep': "A''", 'irrep_id': 'App', 'odd': 'n_14(J,0)'},
                {'even': 'n_14(J,1)', 'irrep': "1E_1''", 'irrep_id': '1E1pp', 'odd': 'n_14(J,6)'},
                {'even': 'n_14(J,1)', 'irrep': "2E_1''", 'irrep_id': '2E1pp', 'odd': 'n_14(J,6)'},
                {'even': 'n_14(J,5)', 'irrep': "1E_2''", 'irrep_id': '1E2pp', 'odd': 'n_14(J,2)'},
                {'even': 'n_14(J,5)', 'irrep': "2E_2''", 'irrep_id': '2E2pp', 'odd': 'n_14(J,2)'},
                {'even': 'n_14(J,3)', 'irrep': "1E_3''", 'irrep_id': '1E3pp', 'odd': 'n_14(J,4)'},
                {'even': 'n_14(J,3)', 'irrep': "2E_3''", 'irrep_id': '2E3pp', 'odd': 'n_14(J,4)'}
            ],
            'parity_label_map': {
                "1E_1'": "1E_1''",
                "1E_1''": "1E_1'",
                "1E_2'": "1E_2''",
                "1E_2''": "1E_2'",
                "1E_3'": "1E_3''",
                "1E_3''": "1E_3'",
                "2E_1'": "2E_1''",
                "2E_1''": "2E_1'",
                "2E_2'": "2E_2''",
                "2E_2''": "2E_2'",
                "2E_3'": "2E_3''",
                "2E_3''": "2E_3'",
                "A'": "A''",
                "A''": "A'"
            },
            'parity_rule': 'D^(J,-(-1)^J)|G = (D^(J,(-1)^J)|G) (x) det_G: at the other parity a block keeps its kets and its label is multiplied by det_G (parity_label_map); inside a 2-D block the partner order, the sign of mu = 2 and the factor i are set by rule 4 at that parity (CONVENTIONS.md section 14.1)',
            'self_conjugacy_condition': '2m = 0 (mod N)',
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
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 1,
                    'dim': 1,
                    'irrep': "A''",
                    'irrep_id': 'App',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': "A''",
                    'irrep_id': 'App',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': "1E_3''",
                    'irrep_id': '1E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': "2E_3''",
                    'irrep_id': '2E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "A''",
                    'irrep_id': 'App',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "1E_3''",
                    'irrep_id': '1E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': "2E_3''",
                    'irrep_id': '2E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "1E_3''",
                    'irrep_id': '1E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': "2E_3''",
                    'irrep_id': '2E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 7,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 7,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(-1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "A''",
                    'irrep_id': 'App',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "1E_3''",
                    'irrep_id': '1E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': "2E_3''",
                    'irrep_id': '2E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "A''",
                    'irrep_id': 'App',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 7,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "A''",
                    'irrep_id': 'App',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 7,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(-1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "1E_3''",
                    'irrep_id': '1E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': "2E_3''",
                    'irrep_id': '2E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 7,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 7,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(-1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -9,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -9}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "A''",
                    'irrep_id': 'App',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "1E_3''",
                    'irrep_id': '1E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': "2E_3''",
                    'irrep_id': '2E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "A'",
                    'irrep_id': 'Ap',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "1E_1'",
                    'irrep_id': '1E1p',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "2E_1'",
                    'irrep_id': '2E1p',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "1E_2'",
                    'irrep_id': '1E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "2E_2'",
                    'irrep_id': '2E2p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "1E_3'",
                    'irrep_id': '1E3p',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 10,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 10}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "2E_3'",
                    'irrep_id': '2E3p',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -10,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -10}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "A''",
                    'irrep_id': 'App',
                    'kappa': 1,
                    'kind': 'pm_pair',
                    'seed_m': 7,
                    'seed_sign': 1,
                    'vectors': [
                        {
                            'components': [
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': 7},
                                {'e': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'm': -7}
                            ],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "A''",
                    'irrep_id': 'App',
                    'kappa': 2,
                    'kind': 'pm_pair',
                    'seed_m': 7,
                    'seed_sign': -1,
                    'vectors': [
                        {
                            'components': [{'e': Rational(1,1), 'm': 7}, {'e': Rational(-1,1), 'm': -7}],
                            'mu': 1
                        }
                    ]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "1E_1''",
                    'irrep_id': '1E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "2E_1''",
                    'irrep_id': '2E1pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "1E_2''",
                    'irrep_id': '1E2pp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "2E_2''",
                    'irrep_id': '2E2pp',
                    'kappa': 2,
                    'kind': 'single_ket',
                    'seed_m': -9,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -9}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "1E_3''",
                    'irrep_id': '1E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': "2E_3''",
                    'irrep_id': '2E3pp',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                }
            ],
            'vector_count': 121
        },
        'generating_function': {
            'denominator': [2, 7],
            'numerators': [
                {'coefficients': [1, 0, 0, 0, 0, 0, 0, 1], 'irrep': "A'", 'irrep_id': 'Ap'},
                {'coefficients': [0, 1, 0, 0, 0, 0, 1], 'irrep': "1E_1'", 'irrep_id': '1E1p'},
                {'coefficients': [0, 1, 0, 0, 0, 0, 1], 'irrep': "2E_1'", 'irrep_id': '2E1p'},
                {'coefficients': [0, 0, 1, 0, 0, 1], 'irrep': "1E_2'", 'irrep_id': '1E2p'},
                {'coefficients': [0, 0, 1, 0, 0, 1], 'irrep': "2E_2'", 'irrep_id': '2E2p'},
                {'coefficients': [0, 0, 0, 1, 1], 'irrep': "1E_3'", 'irrep_id': '1E3p'},
                {'coefficients': [0, 0, 0, 1, 1], 'irrep': "2E_3'", 'irrep_id': '2E3p'},
                {'coefficients': [0, 1, 0, 0, 0, 0, 0, 0, 1], 'irrep': "A''", 'irrep_id': 'App'},
                {'coefficients': [0, 0, 1, 0, 0, 0, 0, 1], 'irrep': "1E_1''", 'irrep_id': '1E1pp'},
                {'coefficients': [0, 0, 1, 0, 0, 0, 0, 1], 'irrep': "2E_1''", 'irrep_id': '2E1pp'},
                {'coefficients': [0, 0, 0, 1, 0, 0, 1], 'irrep': "1E_2''", 'irrep_id': '1E2pp'},
                {'coefficients': [0, 0, 0, 1, 0, 0, 1], 'irrep': "2E_2''", 'irrep_id': '2E2pp'},
                {'coefficients': [0, 0, 0, 0, 1, 1], 'irrep': "1E_3''", 'irrep_id': '1E3pp'},
                {'coefficients': [0, 0, 0, 0, 1, 1], 'irrep': "2E_3''", 'irrep_id': '2E3pp'}
            ]
        },
        'status': 'closed-form'
    },
    'subduction_embeddings': {
        'alternative_table_count': 2,
        'count': 4,
        'embeddings': [
            {
                'class_size': 1,
                'elements': [0],
                'id': 'n00',
                'monomorphism': {'count': 1, 'determined': True, 'distinct_subductions': 1, 'map': [0], 'setting': []},
                'normal': True,
                'normalizer_order': 14,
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
                        'irrep': 'Ap',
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
                        'irrep': '1E1p',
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
                        'irrep': '2E1p',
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
                        'irrep': '1E2p',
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
                        'irrep': '2E2p',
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
                        'irrep': '1E3p',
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
                        'irrep': '2E3p',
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
                        'irrep': 'App',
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
                        'irrep': '1E1pp',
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
                        'irrep': '2E1pp',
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
                        'irrep': '1E2pp',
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
                        'irrep': '2E2pp',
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
                        'irrep': '1E3pp',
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
                        'irrep': '2E3pp',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 14, 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'},
                'transversal': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
            },
            {
                'class_size': 1,
                'elements': [0, 7],
                'id': 'n01',
                'monomorphism': {
                    'count': 1,
                    'determined': True,
                    'distinct_subductions': 1,
                    'map': [0, 7],
                    'setting': [
                        {
                            'g_class': 'sh',
                            'g_index': 7,
                            'g_symbol': 'sigma_h',
                            'h_index': 1,
                            'h_symbol': 'sigma_v'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 14,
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
                        'irrep': 'Ap',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}]
                    },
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
                        'irrep': '1E1p',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}]
                    },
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
                        'irrep': '2E1p',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}]
                    },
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
                        'irrep': '1E2p',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}]
                    },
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
                        'irrep': '2E2p',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}]
                    },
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
                        'irrep': '1E3p',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}]
                    },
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
                        'irrep': '2E3p',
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
                        'irrep': 'App',
                        'terms': [{'irrep': 'App', 'multiplicity': 1}]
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
                        'irrep': '1E1pp',
                        'terms': [{'irrep': 'App', 'multiplicity': 1}]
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
                        'irrep': '2E1pp',
                        'terms': [{'irrep': 'App', 'multiplicity': 1}]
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
                        'irrep': '1E2pp',
                        'terms': [{'irrep': 'App', 'multiplicity': 1}]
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
                        'irrep': '2E2pp',
                        'terms': [{'irrep': 'App', 'multiplicity': 1}]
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
                        'irrep': '1E3pp',
                        'terms': [{'irrep': 'App', 'multiplicity': 1}]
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
                        'irrep': '2E3pp',
                        'terms': [{'irrep': 'App', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 7, 'o3_class': 'C1v', 'order': 2, 'schoenflies': 'C_1v'},
                'transversal': [0, 1, 2, 3, 4, 5, 6]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 6, 5, 4, 3, 2, 1],
                        'setting': [
                            {'g_class': 'C76', 'g_index': 6, 'g_symbol': 'C_7^6', 'h_index': 1, 'h_symbol': 'C_7'}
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
                                'irrep': 'Ap',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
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
                                'irrep': '1E1p',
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
                                'irrep': '2E1p',
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E2p',
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E2p',
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E3p',
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E3p',
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                'irrep': 'App',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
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
                                'irrep': '1E1pp',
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
                                'irrep': '2E1pp',
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E2pp',
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E2pp',
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E3pp',
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E3pp',
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6],
                'id': 'n02',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6],
                    'setting': [
                        {'g_class': 'C7', 'g_index': 1, 'g_symbol': 'C_7', 'h_index': 1, 'h_symbol': 'C_7'}
                    ]
                },
                'normal': True,
                'normalizer_order': 14,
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
                        'irrep': 'Ap',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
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
                        'irrep': '1E1p',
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
                        'irrep': '2E1p',
                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E2p',
                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E2p',
                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E3p',
                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E3p',
                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                        'irrep': 'App',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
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
                        'irrep': '1E1pp',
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
                        'irrep': '2E1pp',
                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E2pp',
                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E2',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E2pp',
                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E3pp',
                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E3pp',
                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 2, 'o3_class': 'C7', 'order': 7, 'schoenflies': 'C_7'},
                'transversal': [0, 7]
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 6, 5, 4, 3, 2, 1, 7, 13, 12, 11, 10, 9, 8],
                        'setting': [
                            {'g_class': 'C76', 'g_index': 6, 'g_symbol': 'C_7^6', 'h_index': 1, 'h_symbol': 'C_7'},
                            {
                                'g_class': 'sh',
                                'g_index': 7,
                                'g_symbol': 'sigma_h',
                                'h_index': 7,
                                'h_symbol': 'sigma_h'
                            }
                        ],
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
                                'irrep': 'Ap',
                                'terms': [{'irrep': 'Ap', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1p',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E1p',
                                'terms': [{'irrep': '2E1p', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1p',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E1p',
                                'terms': [{'irrep': '1E1p', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2p',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E2p',
                                'terms': [{'irrep': '2E2p', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2p',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E2p',
                                'terms': [{'irrep': '1E2p', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3p',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E3p',
                                'terms': [{'irrep': '2E3p', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3p',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E3p',
                                'terms': [{'irrep': '1E3p', 'multiplicity': 1}]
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
                                'irrep': 'App',
                                'terms': [{'irrep': 'App', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E1pp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E1pp',
                                'terms': [{'irrep': '2E1pp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E1pp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E1pp',
                                'terms': [{'irrep': '1E1pp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E2pp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E2pp',
                                'terms': [{'irrep': '2E2pp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E2pp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E2pp',
                                'terms': [{'irrep': '1E2pp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E3pp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '1E3pp',
                                'terms': [{'irrep': '2E3pp', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E3pp',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'dim': 1,
                                'irrep': '2E3pp',
                                'terms': [{'irrep': '1E3pp', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'class_size': 1,
                'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                'id': 'n03',
                'monomorphism': {
                    'count': 2,
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                    'setting': [
                        {'g_class': 'C7', 'g_index': 1, 'g_symbol': 'C_7', 'h_index': 1, 'h_symbol': 'C_7'},
                        {
                            'g_class': 'sh',
                            'g_index': 7,
                            'g_symbol': 'sigma_h',
                            'h_index': 7,
                            'h_symbol': 'sigma_h'
                        }
                    ]
                },
                'normal': True,
                'normalizer_order': 14,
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
                        'irrep': 'Ap',
                        'terms': [{'irrep': 'Ap', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1p',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E1p',
                        'terms': [{'irrep': '1E1p', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1p',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E1p',
                        'terms': [{'irrep': '2E1p', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E2p',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E2p',
                        'terms': [{'irrep': '1E2p', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E2p',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E2p',
                        'terms': [{'irrep': '2E2p', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3p',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E3p',
                        'terms': [{'irrep': '1E3p', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3p',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E3p',
                        'terms': [{'irrep': '2E3p', 'multiplicity': 1}]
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
                        'irrep': 'App',
                        'terms': [{'irrep': 'App', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E1pp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E1pp',
                        'terms': [{'irrep': '1E1pp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E1pp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E1pp',
                        'terms': [{'irrep': '2E1pp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E2pp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E2pp',
                        'terms': [{'irrep': '1E2pp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E2pp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E2pp',
                        'terms': [{'irrep': '2E2pp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '1E3pp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '1E3pp',
                        'terms': [{'irrep': '1E3pp', 'multiplicity': 1}]
                    },
                    {
                        'blocks': [
                            {
                                'N': Rational(1,1),
                                'irrep': '2E3pp',
                                'kappa': 1,
                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                'separation': 'unique'
                            }
                        ],
                        'dim': 1,
                        'irrep': '2E3pp',
                        'terms': [{'irrep': '2E3pp', 'multiplicity': 1}]
                    }
                ],
                'subgroup': {'index': 1, 'o3_class': 'C7h', 'order': 14, 'schoenflies': 'C_7h'},
                'transversal': [0]
            }
        ],
        'embeddings_with_alternative_settings': 2
    },
    'subduction_o3': {
        'J_max_tabulated': 20,
        'domain': 'integer J',
        'embedding': {'id': 'C_7h/standard'},
        'parities': {
            'g': {
                'increment': {
                    '1E1p': 2,
                    '1E1pp': 2,
                    '1E2p': 2,
                    '1E2pp': 2,
                    '1E3p': 2,
                    '1E3pp': 2,
                    '2E1p': 2,
                    '2E1pp': 2,
                    '2E2p': 2,
                    '2E2pp': 2,
                    '2E3p': 2,
                    '2E3pp': 2,
                    'Ap': 2,
                    'App': 2
                },
                'residues': [
                    {
                        '1E1p': 0,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 0,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 0,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 0,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 1,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 0,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 0,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 2,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 2,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 1,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 1,
                        'App': 2
                    }
                ],
                'table': [
                    {
                        '1E1p': 0,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 0,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 0,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 0,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 1,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 0,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 0,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 0,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 0,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 0
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 2,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 2,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 1,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 1,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 1,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 1,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 1,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 3,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 3,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 3,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 3,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 3,
                        '1E2p': 3,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 3,
                        '2E2p': 3,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 3,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 3,
                        '1E2p': 3,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 3,
                        '2E1p': 2,
                        '2E1pp': 3,
                        '2E2p': 3,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 3,
                        'Ap': 3,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 3,
                        '1E2p': 3,
                        '1E2pp': 2,
                        '1E3p': 3,
                        '1E3pp': 3,
                        '2E1p': 2,
                        '2E1pp': 3,
                        '2E2p': 3,
                        '2E2pp': 2,
                        '2E3p': 3,
                        '2E3pp': 3,
                        'Ap': 3,
                        'App': 2
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 3,
                        '1E2p': 3,
                        '1E2pp': 3,
                        '1E3p': 3,
                        '1E3pp': 3,
                        '2E1p': 2,
                        '2E1pp': 3,
                        '2E2p': 3,
                        '2E2pp': 3,
                        '2E3p': 3,
                        '2E3pp': 3,
                        'Ap': 3,
                        'App': 2
                    },
                    {
                        '1E1p': 3,
                        '1E1pp': 3,
                        '1E2p': 3,
                        '1E2pp': 3,
                        '1E3p': 3,
                        '1E3pp': 3,
                        '2E1p': 3,
                        '2E1pp': 3,
                        '2E2p': 3,
                        '2E2pp': 3,
                        '2E3p': 3,
                        '2E3pp': 3,
                        'Ap': 3,
                        'App': 2
                    }
                ]
            },
            'u': {
                'increment': {
                    '1E1p': 2,
                    '1E1pp': 2,
                    '1E2p': 2,
                    '1E2pp': 2,
                    '1E3p': 2,
                    '1E3pp': 2,
                    '2E1p': 2,
                    '2E1pp': 2,
                    '2E2p': 2,
                    '2E2pp': 2,
                    '2E3p': 2,
                    '2E3pp': 2,
                    'Ap': 2,
                    'App': 2
                },
                'residues': [
                    {
                        '1E1p': 0,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 0,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 1,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 1,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 0,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 0,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 2,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 1,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 1,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 1
                    }
                ],
                'table': [
                    {
                        '1E1p': 0,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 0,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 0,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 0,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 1,
                        '1E3p': 0,
                        '1E3pp': 0,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 1,
                        '2E3p': 0,
                        '2E3pp': 0,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 0,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 0,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 0,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 0,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 0,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 0,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 0,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 1,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 1,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 1,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 1,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 1,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 1,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 1,
                        '1E3p': 1,
                        '1E3pp': 2,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 1,
                        '2E3p': 1,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 1,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 1,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 1,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 1,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 1
                    },
                    {
                        '1E1p': 2,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 2,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 3
                    },
                    {
                        '1E1p': 3,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 2,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 3,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 2,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 3
                    },
                    {
                        '1E1p': 3,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 3,
                        '1E3p': 2,
                        '1E3pp': 2,
                        '2E1p': 3,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 3,
                        '2E3p': 2,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 3
                    },
                    {
                        '1E1p': 3,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 3,
                        '1E3p': 3,
                        '1E3pp': 2,
                        '2E1p': 3,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 3,
                        '2E3p': 3,
                        '2E3pp': 2,
                        'Ap': 2,
                        'App': 3
                    },
                    {
                        '1E1p': 3,
                        '1E1pp': 2,
                        '1E2p': 2,
                        '1E2pp': 3,
                        '1E3p': 3,
                        '1E3pp': 3,
                        '2E1p': 3,
                        '2E1pp': 2,
                        '2E2p': 2,
                        '2E2pp': 3,
                        '2E3p': 3,
                        '2E3pp': 3,
                        'Ap': 2,
                        'App': 3
                    },
                    {
                        '1E1p': 3,
                        '1E1pp': 2,
                        '1E2p': 3,
                        '1E2pp': 3,
                        '1E3p': 3,
                        '1E3pp': 3,
                        '2E1p': 3,
                        '2E1pp': 2,
                        '2E2p': 3,
                        '2E2pp': 3,
                        '2E3p': 3,
                        '2E3pp': 3,
                        'Ap': 2,
                        'App': 3
                    },
                    {
                        '1E1p': 3,
                        '1E1pp': 3,
                        '1E2p': 3,
                        '1E2pp': 3,
                        '1E3p': 3,
                        '1E3pp': 3,
                        '2E1p': 3,
                        '2E1pp': 3,
                        '2E2p': 3,
                        '2E2pp': 3,
                        '2E3p': 3,
                        '2E3pp': 3,
                        'Ap': 2,
                        'App': 3
                    }
                ]
            }
        },
        'period': 14
    },
    'subgroup_lattice': {
        'counts': {
            'g_classes': 4,
            'g_classes_by_order': {'1': 1, '14': 1, '2': 1, '7': 1},
            'o3_classes': 4,
            'o3_classes_by_order': {'1': 1, '14': 1, '2': 1, '7': 1},
            'subgroups': 4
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
                    'upper_elements': [0, 7]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n00',
                'upper': 'n02',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0],
                    'lower_poles': [{'kind': 'none'}],
                    'lower_symbols': ['E'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6]
                }
            },
            {
                'embeddings_in_upper': 1,
                'index': 7,
                'lower': 'n01',
                'upper': 'n03',
                'witness': {
                    'conjugator': 0,
                    'conjugator_symbol': 'E',
                    'lower_elements': [0, 7],
                    'lower_poles': [
                        {'kind': 'none'},
                        {
                            'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                            'kind': 'plane_normal'
                        }
                    ],
                    'lower_symbols': ['E', 'sigma_h'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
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
                    'lower_elements': [0, 1, 2, 3, 4, 5, 6],
                    'lower_poles': [
                        {'kind': 'none'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                        {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                    ],
                    'lower_symbols': ['E', 'C_7', 'C_7^2', 'C_7^3', 'C_7^4', 'C_7^5', 'C_7^6'],
                    'upper_elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
                }
            }
        ],
        'nodes': [
            {
                'centralizer': {'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'node': 'n03'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0]}],
                    'representative': {'class_ids': ['E'], 'elements': [0], 'poles': [{'kind': 'none'}], 'symbols': ['E']}
                },
                'id': 'n00',
                'index': 14,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'node': 'n03'},
                'normalizer_order': 14,
                'o3_class': 'C1',
                'o3_schoenflies': 'C_1',
                'order': 1
            },
            {
                'centralizer': {'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'node': 'n03'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [{'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 7]}],
                    'representative': {
                        'class_ids': ['E', 'sh'],
                        'elements': [0, 7],
                        'poles': [
                            {'kind': 'none'},
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            }
                        ],
                        'symbols': ['E', 'sigma_h']
                    }
                },
                'id': 'n01',
                'index': 7,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'node': 'n03'},
                'normalizer_order': 14,
                'o3_class': 'C1v',
                'o3_schoenflies': 'C_s',
                'order': 2
            },
            {
                'centralizer': {'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'node': 'n03'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {'conjugator': 0, 'conjugator_symbol': 'E', 'elements': [0, 1, 2, 3, 4, 5, 6]}
                    ],
                    'representative': {
                        'class_ids': ['C7', 'C72', 'C73', 'C74', 'C75', 'C76', 'E'],
                        'elements': [0, 1, 2, 3, 4, 5, 6],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': ['E', 'C_7', 'C_7^2', 'C_7^3', 'C_7^4', 'C_7^5', 'C_7^6']
                    }
                },
                'id': 'n02',
                'index': 2,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'node': 'n03'},
                'normalizer_order': 14,
                'o3_class': 'C7',
                'o3_schoenflies': 'C_7',
                'order': 7
            },
            {
                'centralizer': {'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'node': 'n03'},
                'class_size': 1,
                'embedding': {
                    'kind': 'G-conjugacy class of subgroups',
                    'members': [
                        {
                            'conjugator': 0,
                            'conjugator_symbol': 'E',
                            'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
                        }
                    ],
                    'representative': {
                        'class_ids': ['C7', 'C72', 'C73', 'C74', 'C75', 'C76', 'E', 'S7', 'S711', 'S713', 'S73', 'S75', 'S79', 'sh'],
                        'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                        'poles': [
                            {'kind': 'none'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {
                                'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)],
                                'kind': 'plane_normal'
                            },
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'},
                            {'cartesian': [Rational(0,1), Rational(0,1), Rational(1,1)], 'kind': 'axis'}
                        ],
                        'symbols': [
                            'E',
                            'C_7',
                            'C_7^2',
                            'C_7^3',
                            'C_7^4',
                            'C_7^5',
                            'C_7^6',
                            'sigma_h',
                            'S_7',
                            'S_7^9',
                            'S_7^3',
                            'S_7^11',
                            'S_7^5',
                            'S_7^13'
                        ]
                    }
                },
                'id': 'n03',
                'index': 1,
                'normal': True,
                'normalizer': {'elements': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 'node': 'n03'},
                'normalizer_order': 14,
                'o3_class': 'C7h',
                'o3_schoenflies': 'C_7h',
                'order': 14
            }
        ]
    },
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'Ap',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '1E1p',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '2E1p',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '1E2p',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '2E2p',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '1E3p',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '2E3p',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'App',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '1E1pp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '2E1pp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '1E2pp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '2E2pp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '1E3pp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 6, '2,1': 0, '2,2': 8, '3,1': 6},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 8, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 6, '2,1': 4, '2,2': 8, '3,1': 6},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': '2E3pp',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [1, 0, 0, 0, 0, 0, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 19, '1,2': 0, '1,3': 46, '2,1': 0, '2,2': 58, '3,1': 46},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 32, '2,2': 58, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 19, '1,2': 32, '1,3': 46, '2,1': 32, '2,2': 58, '3,1': 46},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [3, 4, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 4, 3]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [3, 0, 6, 0, 0, 2, 0, 7]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 37, '1,2': 2, '1,3': 104, '2,1': 2, '2,2': 128, '3,1': 104},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 2, '1,3': 8, '2,1': 68, '2,2': 128, '3,1': 8},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 37, '1,2': 68, '1,3': 104, '2,1': 68, '2,2': 128, '3,1': 104},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial': {
                    'denominator': [1, 2, 14],
                    'numerator': [5, 8, 6, 4, 2, 0, 0, 0, 0, 0, 2, 4, 6, 8, 5]
                },
                'polar': {'denominator': [2, 2, 7], 'numerator': [5, 0, 14, 2, 6, 10, 0, 13]}
            }
        }
    ]
}
