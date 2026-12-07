# Cinf (C_inf): data/json/Cinf.json as a Python dict of SymPy values.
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
                'irreps': ['1E_1', '2E_1'],
                'kind': 'polar',
                'name': 'p_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': False,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['1E_1', '2E_1'],
                'kind': 'polar',
                'name': 'p_y',
                'poly': {'0,1,0': Rational(1,1)},
                'set': 'p',
                'single_irrep': False,
                'space': 'polar-1'
            },
            {
                'J': 1,
                'irreps': ['A'],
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
                'irreps': ['1E_2', '2E_2'],
                'kind': 'polar',
                'name': 'd_x2-y2',
                'poly': {'0,2,0': Rational(-1,1), '2,0,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['1E_2', '2E_2'],
                'kind': 'polar',
                'name': 'd_xy',
                'poly': {'1,1,0': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['1E_1', '2E_1'],
                'kind': 'polar',
                'name': 'd_yz',
                'poly': {'0,1,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 2,
                'irreps': ['1E_1', '2E_1'],
                'kind': 'polar',
                'name': 'd_zx',
                'poly': {'1,0,1': Rational(1,1)},
                'set': 'd',
                'single_irrep': False,
                'space': 'polar-2'
            },
            {
                'J': 3,
                'irreps': ['A'],
                'kind': 'polar',
                'name': 'f_z3',
                'poly': {'0,0,3': Rational(2,1), '0,2,1': Rational(-3,1), '2,0,1': Rational(-3,1)},
                'set': 'f',
                'single_irrep': True,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E_1', '2E_1'],
                'kind': 'polar',
                'name': 'f_xz2',
                'poly': {'1,0,2': Rational(4,1), '1,2,0': Rational(-1,1), '3,0,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E_1', '2E_1'],
                'kind': 'polar',
                'name': 'f_yz2',
                'poly': {'0,1,2': Rational(4,1), '0,3,0': Rational(-1,1), '2,1,0': Rational(-1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E_2', '2E_2'],
                'kind': 'polar',
                'name': 'f_z(x2-y2)',
                'poly': {'0,2,1': Rational(-1,1), '2,0,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E_2', '2E_2'],
                'kind': 'polar',
                'name': 'f_xyz',
                'poly': {'1,1,1': Rational(1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E_3', '2E_3'],
                'kind': 'polar',
                'name': 'f_x(x2-3y2)',
                'poly': {'1,2,0': Rational(-3,1), '3,0,0': Rational(1,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 3,
                'irreps': ['1E_3', '2E_3'],
                'kind': 'polar',
                'name': 'f_y(3x2-y2)',
                'poly': {'0,3,0': Rational(-1,1), '2,1,0': Rational(3,1)},
                'set': 'f',
                'single_irrep': False,
                'space': 'polar-3'
            },
            {
                'J': 1,
                'irreps': ['1E_1', '2E_1'],
                'kind': 'axial',
                'name': 'R_x',
                'poly': {'1,0,0': Rational(1,1)},
                'set': 'axial',
                'single_irrep': False,
                'space': 'axial-1'
            },
            {
                'J': 1,
                'irreps': ['1E_1', '2E_1'],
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
                        'irrep': 'A',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E_1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E_1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'polar-1',
                'kind': 'polar',
                'multiplicities': {'1E_1': 1, '2E_1': 1, 'A': 1},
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
                        'basis': [{'0,1,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E_1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E_1',
                        'multiplicity': 1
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'polar-2',
                'kind': 'polar',
                'multiplicities': {'1E_1': 1, '1E_2': 1, '2E_1': 1, '2E_2': 1, 'A': 2},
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
                        'irrep': '1E_1',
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
                        'irrep': '2E_1',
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
                        'multiplicity': 1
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
                        'irrep': '1E_3',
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
                        'irrep': '2E_3',
                        'multiplicity': 1
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'polar-3',
                'kind': 'polar',
                'multiplicities': {'1E_1': 2, '1E_2': 1, '1E_3': 1, '2E_1': 2, '2E_2': 1, '2E_3': 1, 'A': 2},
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
                        'irrep': 'A',
                        'multiplicity': 3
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
                        'irrep': '1E_1',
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
                        'irrep': '2E_1',
                        'multiplicity': 2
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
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
                        'irrep': '1E_3',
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
                        'irrep': '2E_3',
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
                        'irrep': '1E_4',
                        'multiplicity': 1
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
                        'irrep': '2E_4',
                        'multiplicity': 1
                    }
                ],
                'dim': 15,
                'harmonic_dim': 9,
                'id': 'polar-4',
                'kind': 'polar',
                'multiplicities': {
                    '1E_1': 2,
                    '1E_2': 2,
                    '1E_3': 1,
                    '1E_4': 1,
                    '2E_1': 2,
                    '2E_2': 2,
                    '2E_3': 1,
                    '2E_4': 1,
                    'A': 3
                },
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
                        'basis': [{'0,1,0': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E_1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,0': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,0': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E_1',
                        'multiplicity': 1
                    }
                ],
                'dim': 3,
                'harmonic_dim': 3,
                'id': 'axial-1',
                'kind': 'axial',
                'multiplicities': {'1E_1': 1, '2E_1': 1, 'A': 1},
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
                        'basis': [{'0,1,1': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '1E_1',
                        'multiplicity': 1
                    },
                    {
                        'basis': [{'0,1,1': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), '1,0,1': Rational(1,1)}],
                        'dim': 1,
                        'field': 'Q(zeta)',
                        'irrep': '2E_1',
                        'multiplicity': 1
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
                        'multiplicity': 1
                    }
                ],
                'dim': 6,
                'harmonic_dim': 5,
                'id': 'axial-2',
                'kind': 'axial',
                'multiplicities': {'1E_1': 1, '1E_2': 1, '2E_1': 1, '2E_2': 1, 'A': 2},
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
                        'irrep': '1E_1',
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
                        'irrep': '2E_1',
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
                        'multiplicity': 1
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
                        'irrep': '1E_3',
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
                        'irrep': '2E_3',
                        'multiplicity': 1
                    }
                ],
                'dim': 10,
                'harmonic_dim': 7,
                'id': 'axial-3',
                'kind': 'axial',
                'multiplicities': {'1E_1': 2, '1E_2': 1, '1E_3': 1, '2E_1': 2, '2E_2': 1, '2E_3': 1, 'A': 2},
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
                        'irrep': 'A',
                        'multiplicity': 5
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
                        'irrep': '1E_1',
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
                        'irrep': '2E_1',
                        'multiplicity': 3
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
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
                        'irrep': '1E_3',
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
                        'irrep': '2E_3',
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
                        'irrep': '1E_4',
                        'multiplicity': 1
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
                        'irrep': '2E_4',
                        'multiplicity': 1
                    }
                ],
                'dim': 21,
                'id': 'elastic',
                'kind': 'polar',
                'multiplicities': {
                    '1E_1': 3,
                    '1E_2': 3,
                    '1E_3': 1,
                    '1E_4': 1,
                    '2E_1': 3,
                    '2E_2': 3,
                    '2E_3': 1,
                    '2E_4': 1,
                    'A': 5
                },
                'rank': 4
            },
            {
                'blocks': [
                    {
                        'basis': [
                            {'14': Rational(1,1), '25': Rational(-1,1)},
                            {'15': Rational(1,1), '24': Rational(1,1)},
                            {'31': Rational(1,1), '32': Rational(1,1)},
                            {'33': Rational(1,1)}
                        ],
                        'dim': 4,
                        'field': 'Q',
                        'irrep': 'A',
                        'multiplicity': 4
                    },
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
                        'irrep': '1E_1',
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
                        'irrep': '2E_1',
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
                        'multiplicity': 2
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
                        'irrep': '1E_3',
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
                        'irrep': '2E_3',
                        'multiplicity': 1
                    }
                ],
                'dim': 18,
                'id': 'piezoelectric',
                'kind': 'polar',
                'multiplicities': {'1E_1': 4, '1E_2': 2, '1E_3': 1, '2E_1': 4, '2E_2': 2, '2E_3': 1, 'A': 4},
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
                        'irrep': '1E_1',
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
                        'irrep': '2E_1',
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
                        'multiplicity': 2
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
                        'irrep': '1E_3',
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
                        'irrep': '2E_3',
                        'multiplicity': 1
                    }
                ],
                'dim': 18,
                'id': 'electrogyration',
                'kind': 'axial',
                'multiplicities': {'1E_1': 4, '1E_2': 2, '1E_3': 1, '2E_1': 4, '2E_2': 2, '2E_3': 1, 'A': 4},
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
                        'irrep': 'A',
                        'multiplicity': 8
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
                        'irrep': '1E_1',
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
                        'irrep': '2E_1',
                        'multiplicity': 6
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
                        'multiplicity': 5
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
                        'irrep': '1E_3',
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
                        'irrep': '2E_3',
                        'multiplicity': 2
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
                        'irrep': '1E_4',
                        'multiplicity': 1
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
                        'irrep': '2E_4',
                        'multiplicity': 1
                    }
                ],
                'dim': 36,
                'id': 'photoelastic',
                'kind': 'polar',
                'multiplicities': {
                    '1E_1': 6,
                    '1E_2': 5,
                    '1E_3': 2,
                    '1E_4': 1,
                    '2E_1': 6,
                    '2E_2': 5,
                    '2E_3': 2,
                    '2E_4': 1,
                    'A': 8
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
                        'irrep': 'A',
                        'multiplicity': 6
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
                        'irrep': '1E_1',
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
                        'irrep': '2E_1',
                        'multiplicity': 5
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
                        'irrep': '1E_2',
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
                        'irrep': '2E_2',
                        'multiplicity': 4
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
                        'irrep': '1E_3',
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
                        'irrep': '2E_3',
                        'multiplicity': 2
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
                        'irrep': '1E_4',
                        'multiplicity': 1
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
                        'irrep': '2E_4',
                        'multiplicity': 1
                    }
                ],
                'dim': 30,
                'id': 'third-harmonic',
                'kind': 'polar',
                'multiplicities': {
                    '1E_1': 5,
                    '1E_2': 4,
                    '1E_3': 2,
                    '1E_4': 1,
                    '2E_1': 5,
                    '2E_2': 4,
                    '2E_3': 2,
                    '2E_4': 1,
                    'A': 6
                },
                'rank': 4
            },
            {
                'dim': 81,
                'id': 'general-4',
                'kind': 'polar',
                'multiplicities': {
                    '1E_1': 16,
                    '1E_2': 10,
                    '1E_3': 4,
                    '1E_4': 1,
                    '2E_1': 16,
                    '2E_2': 10,
                    '2E_3': 4,
                    '2E_4': 1,
                    'A': 19
                },
                'rank': 4
            }
        ]
    },
    'character_functions': {
        'class_space': {
            'components': [
                {
                    'class_size': 1,
                    'coordinate': {'phi': 'phi = 2*pi*t', 'symbol': 't', 't0': [0, 1], 't1': [1, 1], 'unit': 'turn'},
                    'coset': 'proper',
                    'display': 'C_{\\infty}(\\phi)',
                    'distinguished_points': [
                        {'class_size': 1, 'display': 'E', 'id': 'E', 'label': 'E', 'turn': [0, 1]},
                        {'class_size': 1, 'display': 'C_2', 'id': 'C2', 'label': 'C_2', 'turn': [1, 2]}
                    ],
                    'element': 'C(phi)',
                    'haar_mass': [1, 1],
                    'id': 'Cphi',
                    'kind': 'arc',
                    'label': 'C(phi)',
                    'matrix': [['cos x', 'sin x', '0'], ['-sin x', 'cos x', '0'], ['0', '0', '1']],
                    'measure': {'density_dt': [1, 1], 'kind': 'absolutely_continuous'},
                    'square': {'component': 'Cphi', 't_multiplier': 2}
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
                    }
                },
                'conjugate_of': None,
                'degeneracy': 'one irrep',
                'dim': 1,
                'frobenius_schur': 1,
                'id': 'A',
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(1,1), 'E': Rational(1,1)},
                        'index': {'reason': 'not-defined-for-family', 'value': None},
                        'label': 'A'
                    }
                ],
                'kernel': 'C_inf',
                'label_template': 'A',
                'matrices': {
                    'basis': 'trivial',
                    'dim': 1,
                    'entries': {'Cphi': 'chi'},
                    'note': 'D = [chi] on every component'
                },
                'mulliken': 'A'
            },
            {
                'chi': {
                    'Cphi': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(1,1),
                                'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                                'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                            }
                        ],
                        'var': 'phi'
                    }
                },
                'conjugate_of': '2E',
                'degeneracy': 'one irrep of dimension 1 for every n >= 1',
                'dim': 1,
                'frobenius_schur': 0,
                'id': '1E',
                'image': 'C_inf',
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
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(-1,1), 'E': Rational(1,1)},
                        'index': 1,
                        'label': '1E_1'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 2},
                                        'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(1,1), 'E': Rational(1,1)},
                        'index': 2,
                        'label': '1E_2'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(-1,1), 'E': Rational(1,1)},
                        'index': 3,
                        'label': '1E_3'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 4},
                                        'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(1,1), 'E': Rational(1,1)},
                        'index': 4,
                        'label': '1E_4'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(-1,1), 'E': Rational(1,1)},
                        'index': 5,
                        'label': '1E_5'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 6},
                                        'sin': (Rational(1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(1,1), 'E': Rational(1,1)},
                        'index': 6,
                        'label': '1E_6'
                    }
                ],
                'kernel': 'C_n',
                'label_template': '1E_n',
                'matrices': {
                    'basis': 'trivial',
                    'dim': 1,
                    'entries': {'Cphi': 'chi'},
                    'note': 'D = [chi] on every component'
                },
                'mulliken': '1E_n'
            },
            {
                'chi': {
                    'Cphi': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(1,1),
                                'harmonic': {'coefficient': 1, 'constant': 0, 'index_symbol': 'n'},
                                'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                            }
                        ],
                        'var': 'phi'
                    }
                },
                'conjugate_of': '1E',
                'degeneracy': 'one irrep of dimension 1 for every n >= 1',
                'dim': 1,
                'frobenius_schur': 0,
                'id': '2E',
                'image': 'C_inf',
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
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(-1,1), 'E': Rational(1,1)},
                        'index': 1,
                        'label': '2E_1'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 2},
                                        'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(1,1), 'E': Rational(1,1)},
                        'index': 2,
                        'label': '2E_2'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(-1,1), 'E': Rational(1,1)},
                        'index': 3,
                        'label': '2E_3'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 4},
                                        'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(1,1), 'E': Rational(1,1)},
                        'index': 4,
                        'label': '2E_4'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(-1,1), 'E': Rational(1,1)},
                        'index': 5,
                        'label': '2E_5'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(1,1),
                                        'harmonic': {'coefficient': 0, 'constant': 6},
                                        'sin': (Rational(-1,1)*exp(2*pi*I*Rational(1,4)))
                                    }
                                ],
                                'var': 'phi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(1,1), 'E': Rational(1,1)},
                        'index': 6,
                        'label': '2E_6'
                    }
                ],
                'kernel': 'C_n',
                'label_template': '2E_n',
                'matrices': {
                    'basis': 'trivial',
                    'dim': 1,
                    'entries': {'Cphi': 'chi'},
                    'note': 'D = [chi] on every component'
                },
                'mulliken': '2E_n'
            }
        ],
        'materialised_index_range': [1, 6]
    },
    'clebsch_gordan': {
        'group': 'C_inf',
        'kind': 'family-law',
        'rules': ['exp(i m phi) (x) exp(i n phi) = exp(i (m+n) phi): C = [1], E = [[1]], N = 1']
    },
    'domain': 'continuous',
    'fundamental_domain': {
        'cell': {
            'alpha': {'turn': [0, 1]},
            'beta': {'t0': [0, 1], 't1': [1, 2]},
            'gamma': {'t0': [-1, 2], 't1': [1, 2]},
            'shape': 'slice',
            'volume_element': 'sin(beta) dbeta dgamma'
        },
        'components': ['proper', 'improper'],
        'harmonics': {
            'blocks': 'rotation/Cinf#/subduction_basis',
            'count': [
                {'J': 0, 'harmonics': 1, 'invariants': 1, 'p': 1},
                {'J': 0, 'harmonics': 1, 'invariants': 1, 'p': -1},
                {'J': 1, 'harmonics': 3, 'invariants': 1, 'p': 1},
                {'J': 1, 'harmonics': 3, 'invariants': 1, 'p': -1},
                {'J': 2, 'harmonics': 5, 'invariants': 1, 'p': 1},
                {'J': 2, 'harmonics': 5, 'invariants': 1, 'p': -1},
                {'J': 3, 'harmonics': 7, 'invariants': 1, 'p': 1},
                {'J': 3, 'harmonics': 7, 'invariants': 1, 'p': -1},
                {'J': 4, 'harmonics': 9, 'invariants': 1, 'p': 1},
                {'J': 4, 'harmonics': 9, 'invariants': 1, 'p': -1},
                {'J': 5, 'harmonics': 11, 'invariants': 1, 'p': 1},
                {'J': 5, 'harmonics': 11, 'invariants': 1, 'p': -1},
                {'J': 6, 'harmonics': 13, 'invariants': 1, 'p': 1},
                {'J': 6, 'harmonics': 13, 'invariants': 1, 'p': -1},
                {'J': 7, 'harmonics': 15, 'invariants': 1, 'p': 1},
                {'J': 7, 'harmonics': 15, 'invariants': 1, 'p': -1},
                {'J': 8, 'harmonics': 17, 'invariants': 1, 'p': 1},
                {'J': 8, 'harmonics': 17, 'invariants': 1, 'p': -1},
                {'J': 9, 'harmonics': 19, 'invariants': 1, 'p': 1},
                {'J': 9, 'harmonics': 19, 'invariants': 1, 'p': -1},
                {'J': 10, 'harmonics': 21, 'invariants': 1, 'p': 1},
                {'J': 10, 'harmonics': 21, 'invariants': 1, 'p': -1}
            ],
            'determinant': 'A',
            'euler': 'rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler',
            'generating_function': {
                'denominator': [1, 1],
                'numerators': [
                    {'coefficients': [1, 1], 'irrep_id': 'A', 'parity': '(-1)^J'},
                    {'coefficients': [1, 1], 'irrep_id': 'A', 'parity': '-(-1)^J'}
                ]
            },
            'norm': {
                'divisor': {'coefficient': 2, 'constant': 1, 'index_symbol': 'J'},
                'rule': 'the integral of |f_(kappa,m)|^2 over the domain is vol(domain)/(2J+1)',
                'volume': 'rotation/Cinf#/fundamental_domain/volumes/domain'
            },
            'rule': "f_(kappa,m)(Q) = sum_(m') conj(c_(m')) D^(J,p)(Q)_(m'm), m = J, ..., -J, for the vector c = (c_J, ..., c_-J) of the copy kappa at J of the trivial irrep (p = (-1)^J) or of the determinant character (p = -(-1)^J), the amplitudes of its kets, and D^(J,p) the matrices of O(3) of the relation `euler`; then f_(kappa,m)(g Q) = f_(kappa,m)(Q) for every g of G: a function on the cosets G Q",
            'trivial': 'A'
        },
        'space': {'lens': {'reason': 'not-defined-for-family', 'value': None}, 'name': 'sphere'},
        'volumes': {
            'cell': {'coefficient': [4, 1], 'dimension': 2, 'pi_power': 1},
            'domain': {'coefficient': [8, 1], 'dimension': 2, 'pi_power': 1},
            'group': {'coefficient': [2, 1], 'dimension': 1, 'pi_power': 1},
            'o3': {'coefficient': [16, 1], 'dimension': 3, 'pi_power': 2}
        }
    },
    'fusion': {
        'condition_grammar': ['always', 'm == n', 'm != n', 'm > n', 'm < n'],
        'families': ['A', '1E', '2E'],
        'family_labels': {'1E': '1E_n', '2E': '2E_n', 'A': 'A'},
        'identity': 'A',
        'index_grammar': ['m', 'n', 'm+n', 'm-n', 'n-m', '|m-n|', '2n'],
        'index_symbols': {'a': 'm', 'b': 'n', 'square': 'n'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'family': 'A'},
                'b': {'family': 'A'},
                'condition': 'always',
                'display': 'A (x) A = A',
                'terms': [{'family': 'A', 'mult': 1}]
            },
            {
                'a': {'family': 'A'},
                'b': {'family': '1E', 'index': 'n'},
                'condition': 'always',
                'display': 'A (x) 1E_n = 1E_n',
                'terms': [{'family': '1E', 'index': 'n', 'mult': 1}]
            },
            {
                'a': {'family': 'A'},
                'b': {'family': '2E', 'index': 'n'},
                'condition': 'always',
                'display': 'A (x) 2E_n = 2E_n',
                'terms': [{'family': '2E', 'index': 'n', 'mult': 1}]
            },
            {
                'a': {'family': '1E', 'index': 'm'},
                'b': {'family': '1E', 'index': 'n'},
                'condition': 'always',
                'display': '1E_m (x) 1E_n = 1E_{m+n}',
                'terms': [{'family': '1E', 'index': 'm+n', 'mult': 1}]
            },
            {
                'a': {'family': '1E', 'index': 'm'},
                'b': {'family': '2E', 'index': 'n'},
                'condition': 'm > n',
                'display': '1E_m (x) 2E_n = 1E_{m-n}   (m > n)',
                'terms': [{'family': '1E', 'index': 'm-n', 'mult': 1}]
            },
            {
                'a': {'family': '1E', 'index': 'm'},
                'b': {'family': '2E', 'index': 'n'},
                'condition': 'm == n',
                'display': '1E_m (x) 2E_n = A   (m == n)',
                'terms': [{'family': 'A', 'mult': 1}]
            },
            {
                'a': {'family': '1E', 'index': 'm'},
                'b': {'family': '2E', 'index': 'n'},
                'condition': 'm < n',
                'display': '1E_m (x) 2E_n = 2E_{n-m}   (m < n)',
                'terms': [{'family': '2E', 'index': 'n-m', 'mult': 1}]
            },
            {
                'a': {'family': '2E', 'index': 'm'},
                'b': {'family': '2E', 'index': 'n'},
                'condition': 'always',
                'display': '2E_m (x) 2E_n = 2E_{m+n}',
                'terms': [{'family': '2E', 'index': 'm+n', 'mult': 1}]
            }
        ],
        'squares': [
            {
                'antisymmetric': [],
                'display': 'A (x) A = A',
                'family': 'A',
                'symmetric': [{'family': 'A', 'mult': 1}]
            },
            {
                'antisymmetric': [],
                'display': '1E_n (x) 1E_n = 1E_{2n}',
                'family': '1E',
                'index': 'n',
                'symmetric': [{'family': '1E', 'index': '2n', 'mult': 1}]
            },
            {
                'antisymmetric': [],
                'display': '2E_n (x) 2E_n = 2E_{2n}',
                'family': '2E',
                'index': 'n',
                'symmetric': [{'family': '2E', 'index': '2n', 'mult': 1}]
            }
        ]
    },
    'group': {
        'abstract_type': 'SO(2)',
        'allowed_properties': [
            {
                'jahn': 'V',
                'properties': ['pyroelectricity', 'the electrocaloric effect'],
                'spaces': ['polar-1']
            },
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
        'altmann_T': {'reason': 'not-in-source', 'value': None},
        'center': {
            'index': 1,
            'o3_class': 'Cinf',
            'order': {'reason': 'continuous-group', 'value': None},
            'schoenflies': 'C_inf'
        },
        'centralizer': {'normalizer_index': 2, 'schoenflies': 'C_infh'},
        'commutator_subgroup': {
            'index': {'reason': 'continuous-group', 'value': None},
            'o3_class': 'C1',
            'order': 1,
            'schoenflies': 'C_1'
        },
        'contains_inversion': False,
        'contains_sigma_h': False,
        'conway_smith': {'reason': 'not-in-source', 'value': None},
        'crystal_family': {'reason': 'not-defined-for-family', 'value': None},
        'crystal_system': {'reason': 'not-defined-for-family', 'value': None},
        'crystallographic': False,
        'determinant_character': 'A',
        'family': {'reason': 'not-defined-for-family', 'value': None},
        'gap_smallgroup_id': {'reason': 'continuous-group', 'value': None},
        'hermann_mauguin': 'inf',
        'hk': {'reason': 'not-defined-for-family', 'value': None},
        'ihrig_golubitsky': 'SO(2)',
        'lattices': {'reason': 'not-defined-for-family', 'value': None},
        'laue_class': {'index': 2, 'schoenflies': 'C_infh'},
        'limit_of': {'family': 'Cn'},
        'normalizer': {'index': 4, 'schoenflies': 'D_infh'},
        'o3_conjugates': [],
        'olive': 'SO(2)',
        'orbifold': {'reason': 'not-in-source', 'value': None},
        'order': {'reason': 'continuous-group', 'value': None},
        'polar': True,
        'principal_axis': [0, 0, 1],
        'product_form': {
            'count': {'direct': 0, 'semidirect': 0},
            'decomposable': False,
            'direct': [],
            'rotation_subgroup': {'improper_complements': [], 'index': 1, 'o3_class': 'Cinf', 'schoenflies': 'C_inf'},
            'semidirect': []
        },
        'rotation_subgroup': 'C_inf',
        'schoenflies': 'C_inf',
        'schoenflies_unicode': 'C_\u221e',
        'symmetry_number': {'reason': 'not-in-source', 'value': None},
        'type': 'I'
    },
    'invariants': {
        'hilbert_series': {'denominator': [2, 1], 'numerator': [1]},
        'polynomial_ring': True,
        'polynomials': [
            {'degree': 1, 'generator': True, 'poly': {'0,0,1': Rational(1,1)}, 'primary': True},
            {
                'degree': 2,
                'generator': True,
                'poly': {'0,0,2': Rational(1,1), '0,2,0': Rational(1,1), '2,0,0': Rational(1,1)},
                'primary': True
            }
        ],
        'vector_pairs': [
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
                'kinds': ['polar', 'axial'],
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
        'condition_grammar': ['always', 'J even', 'J odd', 'J < 2n', 'J >= 2n'],
        'families': [
            {
                'family': 'A',
                'rules': {
                    'axial': [{'condition': 'always', 'count': 1}],
                    'polar': [{'condition': 'always', 'count': 1}]
                }
            },
            {
                'family': '1E',
                'from': '1',
                'index': 'n',
                'rules': {
                    'axial': [{'condition': 'always', 'count': 1}],
                    'polar': [{'condition': 'always', 'count': 1}]
                }
            },
            {
                'family': '2E',
                'from': '1',
                'index': 'n',
                'rules': {
                    'axial': [{'condition': 'always', 'count': 1}],
                    'polar': [{'condition': 'always', 'count': 1}]
                }
            }
        ],
        'file': 'data/level_couplings/Cinf.json.gz',
        'levels': [
            {
                'dimension': 1,
                'level': 'A',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [1]},
                    'polar': {'denominator': [1], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'index': '1',
                'level': '1E',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [1]},
                    'polar': {'denominator': [1], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'index': '2',
                'level': '1E',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [1]},
                    'polar': {'denominator': [1], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'index': '3',
                'level': '1E',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [1]},
                    'polar': {'denominator': [1], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'index': '4',
                'level': '1E',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [1]},
                    'polar': {'denominator': [1], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'index': '1',
                'level': '2E',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [1]},
                    'polar': {'denominator': [1], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'index': '2',
                'level': '2E',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [1]},
                    'polar': {'denominator': [1], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'index': '3',
                'level': '2E',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [1]},
                    'polar': {'denominator': [1], 'numerator': [1]}
                }
            },
            {
                'dimension': 1,
                'index': '4',
                'level': '2E',
                'operators': {'terms': [{'irrep': 'A', 'multiplicity': 1}]},
                'properties': {'g_matrix_rank': 1, 'operator_span': 1, 'splits_first_order': {}},
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [1]},
                    'polar': {'denominator': [1], 'numerator': [1]}
                }
            },
            {
                'dimension': 3,
                'level': 'D(1)',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 3},
                        {'index': '1', 'irrep': '1E', 'multiplicity': 2},
                        {'index': '2', 'irrep': '1E', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 7,
                    'splits_first_order': {'axial': [0, 1, 2], 'polar': [0, 1, 2]}
                },
                'rows': {'axial': {'count': [3, 7, 9, 9, 9]}, 'polar': {'count': [3, 7, 9, 9, 9]}},
                'series': {
                    'axial': {'denominator': [1], 'numerator': [3, 4, 2]},
                    'polar': {'denominator': [1], 'numerator': [3, 4, 2]}
                }
            },
            {
                'dimension': 5,
                'level': 'D(2)',
                'operators': {
                    'terms': [
                        {'irrep': 'A', 'multiplicity': 5},
                        {'index': '1', 'irrep': '1E', 'multiplicity': 4},
                        {'index': '2', 'irrep': '1E', 'multiplicity': 3},
                        {'index': '3', 'irrep': '1E', 'multiplicity': 2},
                        {'index': '4', 'irrep': '1E', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 0,
                    'g_matrix_rank': 3,
                    'operator_span': 13,
                    'splits_first_order': {'axial': [0, 1, 2], 'polar': [0, 1, 2]}
                },
                'rows': {
                    'axial': {'count': [5, 13, 19, 23, 25]},
                    'polar': {'count': [5, 13, 19, 23, 25]}
                },
                'series': {
                    'axial': {'denominator': [1], 'numerator': [5, 8, 6, 4, 2]},
                    'polar': {'denominator': [1], 'numerator': [5, 8, 6, 4, 2]}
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
                'orbit': 'pole',
                'position': 't0',
                'stabilizer': {'o3_class': 'Cinf', 'schoenflies': 'C_inf'}
            },
            {
                'orbit': 'circle',
                'position': 'interior',
                'stabilizer': {'o3_class': 'C1', 'schoenflies': 'C_1'}
            },
            {
                'orbit': 'pole',
                'position': 't1',
                'stabilizer': {'o3_class': 'Cinf', 'schoenflies': 'C_inf'}
            }
        ],
        'theta': {'t0': [0, 1], 't1': [1, 2]}
    },
    'schema': 'point-group-atlas/group-continuous/1',
    'subduction_basis': {
        'allowed_m': {
            'families': [
                {'family': 'A', 'label_template': 'A', 'm': '0'},
                {'family': '1E', 'label_template': '1E_n', 'm': 'n'},
                {'family': '2E', 'label_template': '2E_n', 'm': '-n'}
            ]
        },
        'closed_form': {
            'abelian_index': 1,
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
            'flip': {'reason': 'not-defined-for-family', 'value': None},
            'multiplicity': [
                {'even': '1', 'family': 'A', 'label_template': 'A', 'odd': '1'},
                {'even': '[n <= J]', 'family': '1E', 'label_template': '1E_n', 'odd': '[n <= J]'},
                {'even': '[n <= J]', 'family': '2E', 'label_template': '2E_n', 'odd': '[n <= J]'}
            ],
            'parity_label_map': {
                '1E_1': '1E_1',
                '1E_10': '1E_10',
                '1E_2': '1E_2',
                '1E_3': '1E_3',
                '1E_4': '1E_4',
                '1E_5': '1E_5',
                '1E_6': '1E_6',
                '1E_7': '1E_7',
                '1E_8': '1E_8',
                '1E_9': '1E_9',
                '2E_1': '2E_1',
                '2E_10': '2E_10',
                '2E_2': '2E_2',
                '2E_3': '2E_3',
                '2E_4': '2E_4',
                '2E_5': '2E_5',
                '2E_6': '2E_6',
                '2E_7': '2E_7',
                '2E_8': '2E_8',
                '2E_9': '2E_9',
                'A': 'A'
            },
            'parity_rule': 'D^(J,-(-1)^J)|G = (D^(J,(-1)^J)|G) (x) det_G: at the other parity a block keeps its kets and its label is multiplied by det_G (parity_label_map); inside a 2-D block the partner order, the sign of mu = 2 and the factor i are set by rule 4 at that parity (CONVENTIONS.md section 14.1)',
            'self_conjugacy_condition': 'm = 0',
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
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 2,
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
                    'irrep': '1E_2',
                    'irrep_id': '1E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 2,
                    'dim': 1,
                    'irrep': '2E_2',
                    'irrep_id': '2E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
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
                    'irrep': '1E_2',
                    'irrep_id': '1E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': '2E_2',
                    'irrep_id': '2E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': '1E_3',
                    'irrep_id': '1E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 3,
                    'dim': 1,
                    'irrep': '2E_3',
                    'irrep_id': '2E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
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
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '1E_2',
                    'irrep_id': '1E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '2E_2',
                    'irrep_id': '2E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '1E_3',
                    'irrep_id': '1E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '2E_3',
                    'irrep_id': '2E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '1E_4',
                    'irrep_id': '1E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 4,
                    'dim': 1,
                    'irrep': '2E_4',
                    'irrep_id': '2E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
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
                    'irrep': '1E_2',
                    'irrep_id': '1E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '2E_2',
                    'irrep_id': '2E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '1E_3',
                    'irrep_id': '1E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '2E_3',
                    'irrep_id': '2E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '1E_4',
                    'irrep_id': '1E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '2E_4',
                    'irrep_id': '2E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '1E_5',
                    'irrep_id': '1E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 5,
                    'dim': 1,
                    'irrep': '2E_5',
                    'irrep_id': '2E5',
                    'kappa': 1,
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
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '1E_2',
                    'irrep_id': '1E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '2E_2',
                    'irrep_id': '2E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '1E_3',
                    'irrep_id': '1E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '2E_3',
                    'irrep_id': '2E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '1E_4',
                    'irrep_id': '1E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '2E_4',
                    'irrep_id': '2E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '1E_5',
                    'irrep_id': '1E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '2E_5',
                    'irrep_id': '2E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '1E_6',
                    'irrep_id': '1E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 6,
                    'dim': 1,
                    'irrep': '2E_6',
                    'irrep_id': '2E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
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
                    'irrep': '1E_2',
                    'irrep_id': '1E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_2',
                    'irrep_id': '2E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '1E_3',
                    'irrep_id': '1E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_3',
                    'irrep_id': '2E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '1E_4',
                    'irrep_id': '1E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_4',
                    'irrep_id': '2E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '1E_5',
                    'irrep_id': '1E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_5',
                    'irrep_id': '2E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '1E_6',
                    'irrep_id': '1E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_6',
                    'irrep_id': '2E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '1E_7',
                    'irrep_id': '1E7',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 7,
                    'dim': 1,
                    'irrep': '2E_7',
                    'irrep_id': '2E7',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 1}]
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
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_2',
                    'irrep_id': '1E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_2',
                    'irrep_id': '2E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_3',
                    'irrep_id': '1E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_3',
                    'irrep_id': '2E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_4',
                    'irrep_id': '1E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_4',
                    'irrep_id': '2E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_5',
                    'irrep_id': '1E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_5',
                    'irrep_id': '2E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_6',
                    'irrep_id': '1E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_6',
                    'irrep_id': '2E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_7',
                    'irrep_id': '1E7',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_7',
                    'irrep_id': '2E7',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '1E_8',
                    'irrep_id': '1E8',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1}]
                },
                {
                    'J': 8,
                    'dim': 1,
                    'irrep': '2E_8',
                    'irrep_id': '2E8',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': 'A',
                    'irrep_id': 'A',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 0,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 0}], 'mu': 1}]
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
                    'irrep': '1E_2',
                    'irrep_id': '1E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_2',
                    'irrep_id': '2E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_3',
                    'irrep_id': '1E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_3',
                    'irrep_id': '2E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_4',
                    'irrep_id': '1E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_4',
                    'irrep_id': '2E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_5',
                    'irrep_id': '1E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_5',
                    'irrep_id': '2E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_6',
                    'irrep_id': '1E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_6',
                    'irrep_id': '2E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_7',
                    'irrep_id': '1E7',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_7',
                    'irrep_id': '2E7',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_8',
                    'irrep_id': '1E8',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_8',
                    'irrep_id': '2E8',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '1E_9',
                    'irrep_id': '1E9',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1}]
                },
                {
                    'J': 9,
                    'dim': 1,
                    'irrep': '2E_9',
                    'irrep_id': '2E9',
                    'kappa': 1,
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
                    'irrep': '1E_1',
                    'irrep_id': '1E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 1,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 1}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_1',
                    'irrep_id': '2E1',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -1,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -1}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_2',
                    'irrep_id': '1E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 2}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_2',
                    'irrep_id': '2E2',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -2,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -2}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_3',
                    'irrep_id': '1E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 3,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 3}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_3',
                    'irrep_id': '2E3',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -3,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -3}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_4',
                    'irrep_id': '1E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 4}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_4',
                    'irrep_id': '2E4',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -4,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -4}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_5',
                    'irrep_id': '1E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 5,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 5}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_5',
                    'irrep_id': '2E5',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -5,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -5}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_6',
                    'irrep_id': '1E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 6}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_6',
                    'irrep_id': '2E6',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -6,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -6}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_7',
                    'irrep_id': '1E7',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 7,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 7}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_7',
                    'irrep_id': '2E7',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -7,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -7}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_8',
                    'irrep_id': '1E8',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 8}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_8',
                    'irrep_id': '2E8',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -8,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -8}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_9',
                    'irrep_id': '1E9',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 9,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 9}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_9',
                    'irrep_id': '2E9',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -9,
                    'vectors': [{'components': [{'e': Rational(-1,1), 'm': -9}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '1E_10',
                    'irrep_id': '1E10',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': 10,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': 10}], 'mu': 1}]
                },
                {
                    'J': 10,
                    'dim': 1,
                    'irrep': '2E_10',
                    'irrep_id': '2E10',
                    'kappa': 1,
                    'kind': 'single_ket',
                    'seed_m': -10,
                    'vectors': [{'components': [{'e': Rational(1,1), 'm': -10}], 'mu': 1}]
                }
            ],
            'vector_count': 121
        },
        'generating_function': {
            'families': [
                {'denominator': [1], 'family': 'A', 'label_template': 'A', 'numerator': '1'},
                {'denominator': [1], 'family': '1E', 'label_template': '1E_n', 'numerator': 't^n'},
                {'denominator': [1], 'family': '2E', 'label_template': '2E_n', 'numerator': 't^n'}
            ]
        },
        'status': 'closed-form'
    },
    'subduction_o3': {
        'J_range': [0, 12],
        'instances': [
            {'J': 0, 'parity': 1, 'terms': [{'irrep': 'A', 'multiplicity': 1}]},
            {'J': 0, 'parity': -1, 'terms': [{'irrep': 'A', 'multiplicity': 1}]},
            {
                'J': 1,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1}
                ]
            },
            {
                'J': 1,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1}
                ]
            },
            {
                'J': 2,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1}
                ]
            },
            {
                'J': 2,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1}
                ]
            },
            {
                'J': 3,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1}
                ]
            },
            {
                'J': 3,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1}
                ]
            },
            {
                'J': 4,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1}
                ]
            },
            {
                'J': 4,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1}
                ]
            },
            {
                'J': 5,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1}
                ]
            },
            {
                'J': 5,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1}
                ]
            },
            {
                'J': 6,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1}
                ]
            },
            {
                'J': 6,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1}
                ]
            },
            {
                'J': 7,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1}
                ]
            },
            {
                'J': 7,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1}
                ]
            },
            {
                'J': 8,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1}
                ]
            },
            {
                'J': 8,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1}
                ]
            },
            {
                'J': 9,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '1E_9', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1},
                    {'irrep': '2E_9', 'multiplicity': 1}
                ]
            },
            {
                'J': 9,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '1E_9', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1},
                    {'irrep': '2E_9', 'multiplicity': 1}
                ]
            },
            {
                'J': 10,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '1E_9', 'multiplicity': 1},
                    {'irrep': '1E_10', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1},
                    {'irrep': '2E_9', 'multiplicity': 1},
                    {'irrep': '2E_10', 'multiplicity': 1}
                ]
            },
            {
                'J': 10,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '1E_9', 'multiplicity': 1},
                    {'irrep': '1E_10', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1},
                    {'irrep': '2E_9', 'multiplicity': 1},
                    {'irrep': '2E_10', 'multiplicity': 1}
                ]
            },
            {
                'J': 11,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '1E_9', 'multiplicity': 1},
                    {'irrep': '1E_10', 'multiplicity': 1},
                    {'irrep': '1E_11', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1},
                    {'irrep': '2E_9', 'multiplicity': 1},
                    {'irrep': '2E_10', 'multiplicity': 1},
                    {'irrep': '2E_11', 'multiplicity': 1}
                ]
            },
            {
                'J': 11,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '1E_9', 'multiplicity': 1},
                    {'irrep': '1E_10', 'multiplicity': 1},
                    {'irrep': '1E_11', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1},
                    {'irrep': '2E_9', 'multiplicity': 1},
                    {'irrep': '2E_10', 'multiplicity': 1},
                    {'irrep': '2E_11', 'multiplicity': 1}
                ]
            },
            {
                'J': 12,
                'parity': 1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '1E_9', 'multiplicity': 1},
                    {'irrep': '1E_10', 'multiplicity': 1},
                    {'irrep': '1E_11', 'multiplicity': 1},
                    {'irrep': '1E_12', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1},
                    {'irrep': '2E_9', 'multiplicity': 1},
                    {'irrep': '2E_10', 'multiplicity': 1},
                    {'irrep': '2E_11', 'multiplicity': 1},
                    {'irrep': '2E_12', 'multiplicity': 1}
                ]
            },
            {
                'J': 12,
                'parity': -1,
                'terms': [
                    {'irrep': 'A', 'multiplicity': 1},
                    {'irrep': '1E_1', 'multiplicity': 1},
                    {'irrep': '1E_2', 'multiplicity': 1},
                    {'irrep': '1E_3', 'multiplicity': 1},
                    {'irrep': '1E_4', 'multiplicity': 1},
                    {'irrep': '1E_5', 'multiplicity': 1},
                    {'irrep': '1E_6', 'multiplicity': 1},
                    {'irrep': '1E_7', 'multiplicity': 1},
                    {'irrep': '1E_8', 'multiplicity': 1},
                    {'irrep': '1E_9', 'multiplicity': 1},
                    {'irrep': '1E_10', 'multiplicity': 1},
                    {'irrep': '1E_11', 'multiplicity': 1},
                    {'irrep': '1E_12', 'multiplicity': 1},
                    {'irrep': '2E_1', 'multiplicity': 1},
                    {'irrep': '2E_2', 'multiplicity': 1},
                    {'irrep': '2E_3', 'multiplicity': 1},
                    {'irrep': '2E_4', 'multiplicity': 1},
                    {'irrep': '2E_5', 'multiplicity': 1},
                    {'irrep': '2E_6', 'multiplicity': 1},
                    {'irrep': '2E_7', 'multiplicity': 1},
                    {'irrep': '2E_8', 'multiplicity': 1},
                    {'irrep': '2E_9', 'multiplicity': 1},
                    {'irrep': '2E_10', 'multiplicity': 1},
                    {'irrep': '2E_11', 'multiplicity': 1},
                    {'irrep': '2E_12', 'multiplicity': 1}
                ]
            }
        ],
        'rule': 'D^(J,p) | C_inf  = A + sum_{n=1..J} (1E_n + 2E_n)   [independent of p]'
    },
    'subduction_subgroups': {
        'continuous': [],
        'count': {'alternative_tables': 10, 'continuous': 0, 'finite': 12},
        'finite': [
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
                'class_ids': ['Cphi'],
                'class_size': 1,
                'elements': [{'component': 'Cphi', 'turn': [0, 1]}],
                'monomorphism': {'count': 1, 'determined': True, 'distinct_subductions': 1, 'map': [0], 'setting': []},
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 1, 'family': 'Cn', 'o3_class': 'C1', 'order': 1, 'schoenflies': 'C_1'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 2, 'family': 'Cn', 'o3_class': 'C2', 'order': 2, 'schoenflies': 'C_2'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [2, 3], 'h_index': 1, 'h_symbol': 'C_3'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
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
                                        'n': 2,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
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
                                        'n': 2,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 3], 'h_index': 1, 'h_symbol': 'C_3'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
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
                                'n': 2,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 3, 'family': 'Cn', 'o3_class': 'C3', 'order': 3, 'schoenflies': 'C_3'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 3, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [3, 4], 'h_index': 1, 'h_symbol': 'C_4'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 2,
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
                                        'n': 3,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 4,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 2,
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
                                        'n': 3,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 4,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 4], 'h_index': 1, 'h_symbol': 'C_4'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 2,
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
                                'n': 3,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 2,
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
                                'n': 3,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 4, 'family': 'Cn', 'o3_class': 'C4', 'order': 4, 'schoenflies': 'C_4'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 4, 3, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [4, 5], 'h_index': 1, 'h_symbol': 'C_5'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 2,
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
                                        'n': 3,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 4,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 2,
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
                                        'n': 3,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 4,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 5], 'h_index': 1, 'h_symbol': 'C_5'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 2,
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
                                'n': 3,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 2,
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
                                'n': 3,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 5, 'family': 'Cn', 'o3_class': 'C5', 'order': 5, 'schoenflies': 'C_5'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 5, 4, 3, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [5, 6], 'h_index': 1, 'h_symbol': 'C_6'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                        'n': 4,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                        'n': 4,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 6], 'h_index': 1, 'h_symbol': 'C_6'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 6, 'family': 'Cn', 'o3_class': 'C6', 'order': 6, 'schoenflies': 'C_6'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 6, 5, 4, 3, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [6, 7], 'h_index': 1, 'h_symbol': 'C_7'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 3,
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
                                        'n': 4,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 7,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 3,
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
                                        'n': 4,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 7,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 7], 'h_index': 1, 'h_symbol': 'C_7'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 3,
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
                                'n': 4,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 7,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 3,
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
                                'n': 4,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 7,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 7, 'family': 'Cn', 'o3_class': 'C7', 'order': 7, 'schoenflies': 'C_7'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 7, 6, 5, 4, 3, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [7, 8], 'h_index': 1, 'h_symbol': 'C_8'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                        'n': 4,
                                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 7,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 8,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                        'n': 4,
                                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 7,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 8,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 8], 'h_index': 1, 'h_symbol': 'C_8'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 7,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 8,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                'n': 4,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 7,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 8,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 8, 'family': 'Cn', 'o3_class': 'C8', 'order': 8, 'schoenflies': 'C_8'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 8, 7, 6, 5, 4, 3, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [8, 9], 'h_index': 1, 'h_symbol': 'C_9'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 4,
                                        'terms': [{'irrep': '2E4', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 5,
                                        'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                        'n': 7,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 8,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 9,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 4,
                                        'terms': [{'irrep': '1E4', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 5,
                                        'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                        'n': 7,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 8,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 9,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 9], 'h_index': 1, 'h_symbol': 'C_9'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                'n': 7,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 8,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 9,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '2E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                'n': 7,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 8,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 9,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 9, 'family': 'Cn', 'o3_class': 'C9', 'order': 9, 'schoenflies': 'C_9'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 9, 8, 7, 6, 5, 4, 3, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [9, 10], 'h_index': 1, 'h_symbol': 'C_10'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 4,
                                        'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 6,
                                        'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                        'n': 7,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                        'n': 8,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 9,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 10,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 4,
                                        'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                        'n': 5,
                                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 6,
                                        'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                        'n': 7,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                        'n': 8,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 9,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 10,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 10], 'h_index': 1, 'h_symbol': 'C_10'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                'n': 7,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                'n': 8,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 9,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 10,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                'n': 5,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                'n': 7,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                'n': 8,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 9,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 10,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 10, 'family': 'Cn', 'o3_class': 'C10', 'order': 10, 'schoenflies': 'C_10'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [10, 11], 'h_index': 1, 'h_symbol': 'C_11'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 4,
                                        'terms': [{'irrep': '2E4', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E5',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 5,
                                        'terms': [{'irrep': '2E5', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E5',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 6,
                                        'terms': [{'irrep': '1E5', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 7,
                                        'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                        'n': 8,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                        'n': 9,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 10,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 11,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 4,
                                        'terms': [{'irrep': '1E4', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E5',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 5,
                                        'terms': [{'irrep': '1E5', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E5',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 6,
                                        'terms': [{'irrep': '2E5', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 7,
                                        'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                        'n': 8,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                        'n': 9,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 10,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 11,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 11], 'h_index': 1, 'h_symbol': 'C_11'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '1E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': '2E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                'n': 8,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                'n': 9,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 10,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 11,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '2E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '2E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 6,
                                'terms': [{'irrep': '1E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                'n': 8,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                'n': 9,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 10,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 11,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 11, 'family': 'Cn', 'o3_class': 'C11', 'order': 11, 'schoenflies': 'C_11'}
            },
            {
                'alternative_settings': [
                    {
                        'map': [0, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
                        'setting': [{'g_component': 'Cphi', 'g_turn': [11, 12], 'h_index': 1, 'h_symbol': 'C_12'}],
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
                                'family': 'A',
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            },
                            {
                                'dim': 1,
                                'family': '1E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 4,
                                        'terms': [{'irrep': '2E4', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E5',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 5,
                                        'terms': [{'irrep': '2E5', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E5',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 7,
                                        'terms': [{'irrep': '1E5', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 8,
                                        'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                        'n': 9,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                        'n': 10,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 11,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 12,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            },
                            {
                                'dim': 1,
                                'family': '2E',
                                'residues': [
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
                                        'n': 1,
                                        'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                        'n': 2,
                                        'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                        'n': 3,
                                        'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 4,
                                        'terms': [{'irrep': '1E4', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '1E5',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 5,
                                        'terms': [{'irrep': '1E5', 'multiplicity': 1}]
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
                                        'n': 6,
                                        'terms': [{'irrep': 'B', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E5',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 7,
                                        'terms': [{'irrep': '2E5', 'multiplicity': 1}]
                                    },
                                    {
                                        'blocks': [
                                            {
                                                'N': Rational(1,1),
                                                'irrep': '2E4',
                                                'kappa': 1,
                                                'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                                'separation': 'unique'
                                            }
                                        ],
                                        'n': 8,
                                        'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                        'n': 9,
                                        'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                        'n': 10,
                                        'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                        'n': 11,
                                        'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                        'n': 12,
                                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                                    }
                                ]
                            }
                        ]
                    }
                ],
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
                    'determined': False,
                    'distinct_subductions': 2,
                    'map': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
                    'setting': [{'g_component': 'Cphi', 'g_turn': [1, 12], 'h_index': 1, 'h_symbol': 'C_12'}]
                },
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'schoenflies': 'C_inf'},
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
                        'family': 'A',
                        'terms': [{'irrep': 'A', 'multiplicity': 1}]
                    },
                    {
                        'dim': 1,
                        'family': '1E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '1E5', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': '2E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': '2E4', 'multiplicity': 1}]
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
                                'n': 9,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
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
                                'n': 10,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 11,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 12,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    },
                    {
                        'dim': 1,
                        'family': '2E',
                        'residues': [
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
                                'n': 1,
                                'terms': [{'irrep': '2E1', 'multiplicity': 1}]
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
                                'n': 2,
                                'terms': [{'irrep': '2E2', 'multiplicity': 1}]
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
                                'n': 3,
                                'terms': [{'irrep': '2E3', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 4,
                                'terms': [{'irrep': '2E4', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '2E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 5,
                                'terms': [{'irrep': '2E5', 'multiplicity': 1}]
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
                                'n': 6,
                                'terms': [{'irrep': 'B', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E5',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 7,
                                'terms': [{'irrep': '1E5', 'multiplicity': 1}]
                            },
                            {
                                'blocks': [
                                    {
                                        'N': Rational(1,1),
                                        'irrep': '1E4',
                                        'kappa': 1,
                                        'partners': [{'mu': 1, 'terms': [{'e': Rational(1,1), 'i': 1}]}],
                                        'separation': 'unique'
                                    }
                                ],
                                'n': 8,
                                'terms': [{'irrep': '1E4', 'multiplicity': 1}]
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
                                'n': 9,
                                'terms': [{'irrep': '1E3', 'multiplicity': 1}]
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
                                'n': 10,
                                'terms': [{'irrep': '1E2', 'multiplicity': 1}]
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
                                'n': 11,
                                'terms': [{'irrep': '1E1', 'multiplicity': 1}]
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
                                'n': 12,
                                'terms': [{'irrep': 'A', 'multiplicity': 1}]
                            }
                        ]
                    }
                ],
                'subgroup': {'N': 12, 'family': 'Cn', 'o3_class': 'C12', 'order': 12, 'schoenflies': 'C_12'}
            }
        ],
        'rules': [
            {
                'N': 'every',
                'family': 'Cn',
                'rules': [
                    {
                        'cases': [{'if': 'always', 'terms': ['A']}],
                        'family': 'A',
                        'tag': {'always': ''},
                        'text': 'A | C_N = A'
                    },
                    {
                        'cases': [
                            {'if': 'q = 0', 'terms': ['A']},
                            {'if': 'q = N/2', 'terms': ['B']},
                            {'if': '0 < q < N/2', 'terms': ['1E_{q}']},
                            {'if': 'N/2 < q < N', 'terms': ['2E_{N-q}']}
                        ],
                        'family': '1E',
                        'q': 'n mod N',
                        'tag': {'always': ''},
                        'text': '1E_n | C_N = A if q = 0, B if q = N/2, 1E_{q} if 0 < q < N/2, 2E_{N-q} if N/2 < q < N; q = n mod N'
                    },
                    {
                        'cases': [
                            {'if': 'q = 0', 'terms': ['A']},
                            {'if': 'q = N/2', 'terms': ['B']},
                            {'if': '0 < q < N/2', 'terms': ['1E_{q}']},
                            {'if': 'N/2 < q < N', 'terms': ['2E_{N-q}']}
                        ],
                        'family': '2E',
                        'q': '-n mod N',
                        'tag': {'always': ''},
                        'text': '2E_n | C_N = A if q = 0, B if q = N/2, 1E_{q} if 0 < q < N/2, 2E_{N-q} if N/2 < q < N; q = -n mod N'
                    }
                ]
            }
        ]
    },
    'vector_series': [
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
            'level': 'A',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1]},
                'polar': {'denominator': [1, 2], 'numerator': [1]}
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
            'index': '1',
            'level': '1E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1]},
                'polar': {'denominator': [1, 2], 'numerator': [1]}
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
            'index': '2',
            'level': '1E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1]},
                'polar': {'denominator': [1, 2], 'numerator': [1]}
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
            'level': '1E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1]},
                'polar': {'denominator': [1, 2], 'numerator': [1]}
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
            'level': '1E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1]},
                'polar': {'denominator': [1, 2], 'numerator': [1]}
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
            'index': '1',
            'level': '2E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1]},
                'polar': {'denominator': [1, 2], 'numerator': [1]}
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
            'index': '2',
            'level': '2E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1]},
                'polar': {'denominator': [1, 2], 'numerator': [1]}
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
            'level': '2E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1]},
                'polar': {'denominator': [1, 2], 'numerator': [1]}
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
            'level': '2E',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [1]},
                'polar': {'denominator': [1, 2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 19, '1,2': 32, '1,3': 46, '2,1': 32, '2,2': 58, '3,1': 46},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 19, '1,2': 32, '1,3': 46, '2,1': 32, '2,2': 58, '3,1': 46},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 19, '1,2': 32, '1,3': 46, '2,1': 32, '2,2': 58, '3,1': 46},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(1)',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [3, 4, 2]},
                'polar': {'denominator': [1, 2], 'numerator': [3, 4, 2]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 37, '1,2': 68, '1,3': 104, '2,1': 68, '2,2': 128, '3,1': 104},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 37, '1,2': 68, '1,3': 104, '2,1': 68, '2,2': 128, '3,1': 104},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 37, '1,2': 68, '1,3': 104, '2,1': 68, '2,2': 128, '3,1': 104},
                    'vectors': ['axial', 'axial']
                }
            ],
            'level': 'D(2)',
            'series': {
                'axial': {'denominator': [1, 2], 'numerator': [5, 8, 6, 4, 2]},
                'polar': {'denominator': [1, 2], 'numerator': [5, 8, 6, 4, 2]}
            }
        }
    ]
}
