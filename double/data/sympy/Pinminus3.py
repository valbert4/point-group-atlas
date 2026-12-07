# Pinminus3 (Pin^-(3)): data/json/Pinminus3.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi

o3d = {
    'character_functions': {
        'class_space': {
            'components': [
                {
                    'class_size': {'reason': 'continuous-group', 'value': None},
                    'coordinate': {
                        'omega': 'omega = 2*pi*t',
                        'psi': 'psi = pi*t',
                        'symbol': 't',
                        't0': [0, 1],
                        't1': [1, 1],
                        'unit': 'turn'
                    },
                    'coset': 'proper',
                    'covers': 'Cphi',
                    'display': '\\tilde{C}(\\omega)',
                    'distinguished_points': [
                        {'class_size': 1, 'display': 'E', 'id': 'E', 'label': 'E', 'turn': [0, 1]},
                        {
                            'class_size': {'reason': 'continuous-group', 'value': None},
                            'display': 'C_2',
                            'id': 'C2',
                            'label': 'C_2',
                            'turn': [1, 2]
                        },
                        {'class_size': 1, 'display': '\\bar{E}', 'id': 'bE', 'label': 'bar E', 'turn': [1, 1]}
                    ],
                    'element': '(R~_z(omega), +1)',
                    'haar_mass': [1, 2],
                    'id': 'Cphi',
                    'kind': 'arc',
                    'label': 'C~(omega)',
                    'matrix': [['exp(-i x)', '0'], ['0', 'exp(+i x)']],
                    'measure': {
                        'density_dt': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(1,2),
                                    'harmonic': {'coefficient': 0, 'constant': 0},
                                    'sin': Rational(0,1)
                                },
                                {
                                    'cos': Rational(-1,2),
                                    'harmonic': {'coefficient': 0, 'constant': 2},
                                    'sin': Rational(0,1)
                                }
                            ],
                            'var': 'psi'
                        },
                        'kind': 'absolutely_continuous'
                    },
                    'square': {'component': 'Cphi', 't_multiplier': 2}
                },
                {
                    'class_size': {'reason': 'continuous-group', 'value': None},
                    'coordinate': {
                        'omega': 'omega = 2*pi*t',
                        'psi': 'psi = pi*t',
                        'symbol': 't',
                        't0': [0, 1],
                        't1': [1, 1],
                        'unit': 'turn'
                    },
                    'coset': 'improper',
                    'covers': 'iCphi',
                    'display': '\\tilde{\\imath}\\,\\tilde{C}(\\omega)',
                    'distinguished_points': [
                        {'class_size': 1, 'display': 'i', 'id': 'i', 'label': 'i', 'turn': [0, 1]},
                        {
                            'class_size': {'reason': 'continuous-group', 'value': None},
                            'display': '\\sigma_h',
                            'id': 'sh',
                            'label': 'sigma_h',
                            'turn': [1, 2]
                        },
                        {'class_size': 1, 'display': '\\bar{i}', 'id': 'bi', 'label': 'bar i', 'turn': [1, 1]}
                    ],
                    'element': '(R~_z(omega), -1)',
                    'haar_mass': [1, 2],
                    'id': 'iCphi',
                    'kind': 'arc',
                    'label': 'i C~(omega)',
                    'matrix': [['exp(-i x)', '0'], ['0', 'exp(+i x)']],
                    'measure': {
                        'density_dt': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(1,2),
                                    'harmonic': {'coefficient': 0, 'constant': 0},
                                    'sin': Rational(0,1)
                                },
                                {
                                    'cos': Rational(-1,2),
                                    'harmonic': {'coefficient': 0, 'constant': 2},
                                    'sin': Rational(0,1)
                                }
                            ],
                            'var': 'psi'
                        },
                        'kind': 'absolutely_continuous'
                    },
                    'square': {'component': 'Cphi', 't_multiplier': 2}
                }
            ],
            'haar': {'normalisation': 'total measure exactly 1', 'symbol': 'dh', 'total_mass': [1, 1]}
        },
        'covering_map': "the point (component, t) of an arc covers the point of G's component of the same id at the angle omega = 2 pi t mod 2 pi (folded into G's range), a point x of an atom G's point x mod pi; a vector family's character is Rotation's, its variable phi = 2 psi",
        'family_count': 2,
        'irrep_count': {'reason': 'continuous-group', 'value': None},
        'irrep_families': [
            {
                'chi': {
                    'Cphi': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(1,1),
                                'harmonic': {
                                    'coefficient': 2,
                                    'constant': 0,
                                    'index_symbol': 'm',
                                    'sum': {
                                        'from': {'coefficient': -1, 'constant': 0, 'index_symbol': 'j'},
                                        'symbol': 'm',
                                        'to': {'coefficient': 1, 'constant': 0, 'index_symbol': 'j'}
                                    }
                                },
                                'sin': Rational(0,1)
                            }
                        ],
                        'var': 'psi'
                    },
                    'iCphi': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(1,1),
                                'harmonic': {
                                    'coefficient': 2,
                                    'constant': 0,
                                    'index_symbol': 'm',
                                    'sum': {
                                        'from': {'coefficient': -1, 'constant': 0, 'index_symbol': 'j'},
                                        'symbol': 'm',
                                        'to': {'coefficient': 1, 'constant': 0, 'index_symbol': 'j'}
                                    }
                                },
                                'sin': Rational(0,1)
                            }
                        ],
                        'var': 'psi'
                    }
                },
                'conjugate_of': None,
                'degeneracy': 'one irrep of dimension 2j+1 for every half-odd j >= 1/2',
                'dim': {'coefficient': 2, 'constant': 1, 'index_symbol': 'j'},
                'frobenius_schur': -1,
                'id': 'Dhalfg',
                'image': 'SU(2)',
                'index': {
                    'cardinality': 'countably infinite',
                    'domain': 'half-odd-integers',
                    'kind': 'family',
                    'min': Rational(1,2),
                    'step': 1,
                    'symbol': 'j',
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
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(2,1),
                            'bE': Rational(-2,1),
                            'bi': Rational(-2,1),
                            'i': Rational(2,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D1hg',
                        'index': Rational(1,2),
                        'label': 'D^(1/2,+)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(4,1),
                            'bE': Rational(-4,1),
                            'bi': Rational(-4,1),
                            'i': Rational(4,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D3hg',
                        'index': Rational(3,2),
                        'label': 'D^(3/2,+)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(6,1),
                            'bE': Rational(-6,1),
                            'bi': Rational(-6,1),
                            'i': Rational(6,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D5hg',
                        'index': Rational(5,2),
                        'label': 'D^(5/2,+)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(8,1),
                            'bE': Rational(-8,1),
                            'bi': Rational(-8,1),
                            'i': Rational(8,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D7hg',
                        'index': Rational(7,2),
                        'label': 'D^(7/2,+)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(10,1),
                            'bE': Rational(-10,1),
                            'bi': Rational(-10,1),
                            'i': Rational(10,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D9hg',
                        'index': Rational(9,2),
                        'label': 'D^(9/2,+)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(12,1),
                            'bE': Rational(-12,1),
                            'bi': Rational(-12,1),
                            'i': Rational(12,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D11hg',
                        'index': Rational(11,2),
                        'label': 'D^(11/2,+)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(14,1),
                            'bE': Rational(-14,1),
                            'bi': Rational(-14,1),
                            'i': Rational(14,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D13hg',
                        'index': Rational(13,2),
                        'label': 'D^(13/2,+)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(16,1),
                            'bE': Rational(-16,1),
                            'bi': Rational(-16,1),
                            'i': Rational(16,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D15hg',
                        'index': Rational(15,2),
                        'label': 'D^(15/2,+)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 17},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 17},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(18,1),
                            'bE': Rational(-18,1),
                            'bi': Rational(-18,1),
                            'i': Rational(18,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D17hg',
                        'index': Rational(17,2),
                        'label': 'D^(17/2,+)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 17},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 19},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 17},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 19},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(20,1),
                            'bE': Rational(-20,1),
                            'bi': Rational(-20,1),
                            'i': Rational(20,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D19hg',
                        'index': Rational(19,2),
                        'label': 'D^(19/2,+)'
                    }
                ],
                'kernel': 'C_i',
                'label_template': 'D^(j,+)',
                'matrices': {
                    'basis': 'spherical: the kets |j,m> of D^(j,+1) (double/CONVENTIONS.md section 26.1), m = j, j-1, ..., -j; partner mu = j - m + 1',
                    'dim': '2j+1',
                    'entries': {
                        'Cphi': {
                            'det': 1,
                            'diag': 'exp(2i m x), m = j, ..., -j',
                            'form': 'diagonal',
                            'trace': 'sum_{m=-j}^{j} cos(2m x)'
                        },
                        'iCphi': {
                            'det': 1,
                            'diag': 'p exp(2i m x), m = j, ..., -j',
                            'form': 'diagonal',
                            'trace': 'p sum_{m=-j}^{j} cos(2m x)'
                        }
                    },
                    'general_element': {
                        'euler': {
                            'd': 'double/SU2#/wigner_d',
                            'relation': "for U = R~_z(alpha) R~_y(beta) R~_z(gamma) (the lifts of section 21.1, product in the order of SU(2) matrices), D^j(U)_{m'm} = exp(-i m' alpha) d^j_{m'm}(beta) exp(-i m gamma), d^j the Wigner d matrix of SU2's wigner_d"
                        },
                        'su2': {
                            'relation': "hat D(U, eps)_{m'm} = p^[eps = -1] conj(D^j(U)_{m m'}) (double/CONVENTIONS.md section 26.1), D^j(U)_{m'm} = sqrt((j+m')! (j-m')! (j+m)! (j-m)!) sum_k a^k b^(j+m'-k) c^(j+m-k) d^(k-m-m') / (k! (j+m'-k)! (j+m-k)! (k-m-m')!), over the k for which every factorial argument is >= 0; U = [[a, b], [c, d]] in SU(2); D^j(U) is the matrix of U on the polynomials u^(j+m) v^(j-m) / sqrt((j+m)! (j-m)!) under u -> a u + c v, v -> b u + d v, and D^(1/2)(U) = U; p the parity of the family (+1 for Dhalf and Dhalfg, -1 for Dhalfu)"
                        }
                    },
                    'note': 'x is psi = pi t: C~(x) stands for the class of the lifts R~_v(2x) about any axis v; entries gives the matrix on the representatives about z, where it is diagonal; general_element gives it on every element'
                },
                'mulliken': 'D^(j,+)'
            },
            {
                'chi': {
                    'Cphi': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(1,1),
                                'harmonic': {
                                    'coefficient': 2,
                                    'constant': 0,
                                    'index_symbol': 'm',
                                    'sum': {
                                        'from': {'coefficient': -1, 'constant': 0, 'index_symbol': 'j'},
                                        'symbol': 'm',
                                        'to': {'coefficient': 1, 'constant': 0, 'index_symbol': 'j'}
                                    }
                                },
                                'sin': Rational(0,1)
                            }
                        ],
                        'var': 'psi'
                    },
                    'iCphi': {
                        'f': 'trig',
                        'terms': [
                            {
                                'cos': Rational(-1,1),
                                'harmonic': {
                                    'coefficient': 2,
                                    'constant': 0,
                                    'index_symbol': 'm',
                                    'sum': {
                                        'from': {'coefficient': -1, 'constant': 0, 'index_symbol': 'j'},
                                        'symbol': 'm',
                                        'to': {'coefficient': 1, 'constant': 0, 'index_symbol': 'j'}
                                    }
                                },
                                'sin': Rational(0,1)
                            }
                        ],
                        'var': 'psi'
                    }
                },
                'conjugate_of': None,
                'degeneracy': 'one irrep of dimension 2j+1 for every half-odd j >= 1/2',
                'dim': {'coefficient': 2, 'constant': 1, 'index_symbol': 'j'},
                'frobenius_schur': -1,
                'id': 'Dhalfu',
                'image': 'SU(2)',
                'index': {
                    'cardinality': 'countably infinite',
                    'domain': 'half-odd-integers',
                    'kind': 'family',
                    'min': Rational(1,2),
                    'step': 1,
                    'symbol': 'j',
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
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(2,1),
                            'bE': Rational(-2,1),
                            'bi': Rational(2,1),
                            'i': Rational(-2,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D1hu',
                        'index': Rational(1,2),
                        'label': 'D^(1/2,-)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(4,1),
                            'bE': Rational(-4,1),
                            'bi': Rational(4,1),
                            'i': Rational(-4,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D3hu',
                        'index': Rational(3,2),
                        'label': 'D^(3/2,-)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(6,1),
                            'bE': Rational(-6,1),
                            'bi': Rational(6,1),
                            'i': Rational(-6,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D5hu',
                        'index': Rational(5,2),
                        'label': 'D^(5/2,-)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(8,1),
                            'bE': Rational(-8,1),
                            'bi': Rational(8,1),
                            'i': Rational(-8,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D7hu',
                        'index': Rational(7,2),
                        'label': 'D^(7/2,-)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(10,1),
                            'bE': Rational(-10,1),
                            'bi': Rational(10,1),
                            'i': Rational(-10,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D9hu',
                        'index': Rational(9,2),
                        'label': 'D^(9/2,-)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(12,1),
                            'bE': Rational(-12,1),
                            'bi': Rational(12,1),
                            'i': Rational(-12,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D11hu',
                        'index': Rational(11,2),
                        'label': 'D^(11/2,-)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(14,1),
                            'bE': Rational(-14,1),
                            'bi': Rational(14,1),
                            'i': Rational(-14,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D13hu',
                        'index': Rational(13,2),
                        'label': 'D^(13/2,-)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(16,1),
                            'bE': Rational(-16,1),
                            'bi': Rational(16,1),
                            'i': Rational(-16,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D15hu',
                        'index': Rational(15,2),
                        'label': 'D^(15/2,-)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 17},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 17},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(18,1),
                            'bE': Rational(-18,1),
                            'bi': Rational(18,1),
                            'i': Rational(-18,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D17hu',
                        'index': Rational(17,2),
                        'label': 'D^(17/2,-)'
                    },
                    {
                        'chi': {
                            'Cphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 17},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 19},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            },
                            'iCphi': {
                                'f': 'trig',
                                'terms': [
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 1},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 3},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 5},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 7},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 9},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 11},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 13},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 15},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 17},
                                        'sin': Rational(0,1)
                                    },
                                    {
                                        'cos': Rational(-2,1),
                                        'harmonic': {'coefficient': 0, 'constant': 19},
                                        'sin': Rational(0,1)
                                    }
                                ],
                                'var': 'psi'
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {
                            'C2': Rational(0,1),
                            'E': Rational(20,1),
                            'bE': Rational(-20,1),
                            'bi': Rational(20,1),
                            'i': Rational(-20,1),
                            'sh': Rational(0,1)
                        },
                        'id': 'D19hu',
                        'index': Rational(19,2),
                        'label': 'D^(19/2,-)'
                    }
                ],
                'kernel': 'C_ib',
                'label_template': 'D^(j,-)',
                'matrices': {
                    'basis': 'spherical: the kets |j,m> of D^(j,-1) (double/CONVENTIONS.md section 26.1), m = j, j-1, ..., -j; partner mu = j - m + 1',
                    'dim': '2j+1',
                    'entries': {
                        'Cphi': {
                            'det': 1,
                            'diag': 'exp(2i m x), m = j, ..., -j',
                            'form': 'diagonal',
                            'trace': 'sum_{m=-j}^{j} cos(2m x)'
                        },
                        'iCphi': {
                            'det': 1,
                            'diag': 'p exp(2i m x), m = j, ..., -j',
                            'form': 'diagonal',
                            'trace': 'p sum_{m=-j}^{j} cos(2m x)'
                        }
                    },
                    'general_element': {
                        'euler': {
                            'd': 'double/SU2#/wigner_d',
                            'relation': "for U = R~_z(alpha) R~_y(beta) R~_z(gamma) (the lifts of section 21.1, product in the order of SU(2) matrices), D^j(U)_{m'm} = exp(-i m' alpha) d^j_{m'm}(beta) exp(-i m gamma), d^j the Wigner d matrix of SU2's wigner_d"
                        },
                        'su2': {
                            'relation': "hat D(U, eps)_{m'm} = p^[eps = -1] conj(D^j(U)_{m m'}) (double/CONVENTIONS.md section 26.1), D^j(U)_{m'm} = sqrt((j+m')! (j-m')! (j+m)! (j-m)!) sum_k a^k b^(j+m'-k) c^(j+m-k) d^(k-m-m') / (k! (j+m'-k)! (j+m-k)! (k-m-m')!), over the k for which every factorial argument is >= 0; U = [[a, b], [c, d]] in SU(2); D^j(U) is the matrix of U on the polynomials u^(j+m) v^(j-m) / sqrt((j+m)! (j-m)!) under u -> a u + c v, v -> b u + d v, and D^(1/2)(U) = U; p the parity of the family (+1 for Dhalf and Dhalfg, -1 for Dhalfu)"
                        }
                    },
                    'note': 'x is psi = pi t: C~(x) stands for the class of the lifts R~_v(2x) about any axis v; entries gives the matrix on the representatives about z, where it is diagonal; general_element gives it on every element'
                },
                'mulliken': 'D^(j,-)'
            }
        ],
        'materialised_index_range': [Rational(1,2), Rational(19,2)],
        'vector_families': 'rotation/O3#/character_functions/irrep_families'
    },
    'clebsch_gordan': {
        'group': 'Pin^-(3)',
        'kind': 'parity-rule',
        'rules': [
            "Pin^-(3): (U, -1) acts on every product ket of D^(j1,p1) (x) D^(j2,p2) as p1 p2 times (U, +1), whose action is D^j1(U)^dagger (x) D^j2(U)^dagger, so the coupled kets carry the parity p1 p2 and <j1 m1, p1; j2 m2, p2 | J M, p> = delta_{p,p1 p2} <j1 m1 j2 m2 | J M>: the coefficients are SU2's (table)"
        ],
        'table': 'double/SU2#/clebsch_gordan',
        'vector_products': 'rotation/O3#/clebsch_gordan/products'
    },
    'domain': 'continuous',
    'fundamental_domain': {
        'harmonics': 'rotation/O3#/fundamental_domain/harmonics',
        'image': 'rotation/O3#/fundamental_domain',
        'space': {'lens': {'reason': 'not-defined-for-family', 'value': None}, 'name': 'point'},
        'volumes': {
            'domain': {'coefficient': [1, 1], 'dimension': 0, 'pi_power': 0},
            'group': {'coefficient': [32, 1], 'dimension': 3, 'pi_power': 2},
            'pin_minus_3': {'coefficient': [32, 1], 'dimension': 3, 'pi_power': 2}
        }
    },
    'fusion': {
        'condition_grammar': ['always'],
        'families': ['Dg', 'Du', 'Dhalfg', 'Dhalfu'],
        'family_labels': {'Dg': 'D^(J,+)', 'Dhalfg': 'D^(j,+)', 'Dhalfu': 'D^(j,-)', 'Du': 'D^(J,-)'},
        'identity': {'family': 'Dg', 'index': 0},
        'index_grammar': ['J1', 'j1', 'j2', 'J', 'j', 'K', '|J1-j2|', 'J1+j2', '|j1-j2|', 'j1+j2', '0', '1', '2j', '2j-1'],
        'index_symbols': {'a': 'J1 or j1', 'b': 'j2', 'square': 'j'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'family': 'Dg', 'index': 'J1'},
                'b': {'family': 'Dhalfg', 'index': 'j2'},
                'condition': 'always',
                'display': 'D^(J1,+) (x) D^(j2,+) = sum_{j=|J1-j2|}^{J1+j2} D^(j,+)',
                'terms': [
                    {
                        'family': 'Dhalfg',
                        'index_range': {'from': '|J1-j2|', 'step': 1, 'symbol': 'j', 'to': 'J1+j2'},
                        'mult': 1
                    }
                ]
            },
            {
                'a': {'family': 'Dg', 'index': 'J1'},
                'b': {'family': 'Dhalfu', 'index': 'j2'},
                'condition': 'always',
                'display': 'D^(J1,+) (x) D^(j2,-) = sum_{j=|J1-j2|}^{J1+j2} D^(j,-)',
                'terms': [
                    {
                        'family': 'Dhalfu',
                        'index_range': {'from': '|J1-j2|', 'step': 1, 'symbol': 'j', 'to': 'J1+j2'},
                        'mult': 1
                    }
                ]
            },
            {
                'a': {'family': 'Du', 'index': 'J1'},
                'b': {'family': 'Dhalfg', 'index': 'j2'},
                'condition': 'always',
                'display': 'D^(J1,-) (x) D^(j2,+) = sum_{j=|J1-j2|}^{J1+j2} D^(j,-)',
                'terms': [
                    {
                        'family': 'Dhalfu',
                        'index_range': {'from': '|J1-j2|', 'step': 1, 'symbol': 'j', 'to': 'J1+j2'},
                        'mult': 1
                    }
                ]
            },
            {
                'a': {'family': 'Du', 'index': 'J1'},
                'b': {'family': 'Dhalfu', 'index': 'j2'},
                'condition': 'always',
                'display': 'D^(J1,-) (x) D^(j2,-) = sum_{j=|J1-j2|}^{J1+j2} D^(j,+)',
                'terms': [
                    {
                        'family': 'Dhalfg',
                        'index_range': {'from': '|J1-j2|', 'step': 1, 'symbol': 'j', 'to': 'J1+j2'},
                        'mult': 1
                    }
                ]
            },
            {
                'a': {'family': 'Dhalfg', 'index': 'j1'},
                'b': {'family': 'Dhalfg', 'index': 'j2'},
                'condition': 'always',
                'display': 'D^(j1,+) (x) D^(j2,+) = sum_{J=|j1-j2|}^{j1+j2} D^(J,+)',
                'terms': [
                    {
                        'family': 'Dg',
                        'index_range': {'from': '|j1-j2|', 'step': 1, 'symbol': 'J', 'to': 'j1+j2'},
                        'mult': 1
                    }
                ]
            },
            {
                'a': {'family': 'Dhalfg', 'index': 'j1'},
                'b': {'family': 'Dhalfu', 'index': 'j2'},
                'condition': 'always',
                'display': 'D^(j1,+) (x) D^(j2,-) = sum_{J=|j1-j2|}^{j1+j2} D^(J,-)',
                'terms': [
                    {
                        'family': 'Du',
                        'index_range': {'from': '|j1-j2|', 'step': 1, 'symbol': 'J', 'to': 'j1+j2'},
                        'mult': 1
                    }
                ]
            },
            {
                'a': {'family': 'Dhalfu', 'index': 'j1'},
                'b': {'family': 'Dhalfu', 'index': 'j2'},
                'condition': 'always',
                'display': 'D^(j1,-) (x) D^(j2,-) = sum_{J=|j1-j2|}^{j1+j2} D^(J,+)',
                'terms': [
                    {
                        'family': 'Dg',
                        'index_range': {'from': '|j1-j2|', 'step': 1, 'symbol': 'J', 'to': 'j1+j2'},
                        'mult': 1
                    }
                ]
            }
        ],
        'squares': [
            {
                'antisymmetric': [
                    {
                        'family': 'Dg',
                        'index_range': {'from': '0', 'step': 2, 'symbol': 'K', 'to': '2j-1'},
                        'mult': 1
                    }
                ],
                'display': 'D^(j,+) (x) D^(j,+) = sum_{K=1}^{2j, step 2} D^(K,+) + {sum_{K=0}^{2j-1, step 2} D^(K,+)}',
                'family': 'Dhalfg',
                'index': 'j',
                'symmetric': [
                    {
                        'family': 'Dg',
                        'index_range': {'from': '1', 'step': 2, 'symbol': 'K', 'to': '2j'},
                        'mult': 1
                    }
                ]
            },
            {
                'antisymmetric': [
                    {
                        'family': 'Dg',
                        'index_range': {'from': '0', 'step': 2, 'symbol': 'K', 'to': '2j-1'},
                        'mult': 1
                    }
                ],
                'display': 'D^(j,-) (x) D^(j,-) = sum_{K=1}^{2j, step 2} D^(K,+) + {sum_{K=0}^{2j-1, step 2} D^(K,+)}',
                'family': 'Dhalfu',
                'index': 'j',
                'symmetric': [
                    {
                        'family': 'Dg',
                        'index_range': {'from': '1', 'step': 2, 'symbol': 'K', 'to': '2j'},
                        'mult': 1
                    }
                ]
            }
        ],
        'vector_rules': 'rotation/O3#/fusion'
    },
    'group': {
        'abstract_type': 'SU(2) x Z_2',
        'alternative_names': [{'source': None, 'symbol': '2K_h'}],
        'altmann_T': {'reason': 'not-in-source', 'value': None},
        'center': {
            'double_class': '2S2',
            'index': {'reason': 'continuous-group', 'value': None},
            'order': 4,
            'symbol': '2C_i'
        },
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': '2C_i'
        },
        'commutator_subgroup': {
            'double_class': 'SU2',
            'index': 2,
            'order': {'reason': 'continuous-group', 'value': None},
            'symbol': 'SU(2)'
        },
        'conway_smith': {'reason': 'not-in-source', 'value': None},
        'cover_of': 'rotation/O3#',
        'gap_smallgroup_id': {'reason': 'continuous-group', 'value': None},
        'hermann_mauguin': '^dinfinfm',
        'hk': {'reason': 'not-defined-for-family', 'value': None},
        'normalizer': {'index': 1, 'symbol': 'Pin^-(3)'},
        'order': {'reason': 'continuous-group', 'value': None},
        'product_form': {
            'count': {'direct': 2, 'semidirect': 0},
            'decomposable': True,
            'direct': [
                {
                    'H': {
                        'class_ids': ['Cphi'],
                        'class_size': 1,
                        'double_class': 'SU2',
                        'index': 2,
                        'order': {'reason': 'continuous-group', 'value': None},
                        'symbol': 'SU(2)'
                    },
                    'K': {
                        'class_ids': ['E', 'i'],
                        'class_size': 1,
                        'double_class': 'S2',
                        'order': 2,
                        'symbol': 'C_i'
                    },
                    'symbol': 'SU(2) x C_i'
                },
                {
                    'H': {
                        'class_ids': ['Cphi'],
                        'class_size': 1,
                        'double_class': 'SU2',
                        'index': 2,
                        'order': {'reason': 'continuous-group', 'value': None},
                        'symbol': 'SU(2)'
                    },
                    'K': {
                        'class_ids': ['E', 'bi'],
                        'class_size': 1,
                        'double_class': 'S2b',
                        'order': 2,
                        'symbol': 'C_ib'
                    },
                    'symbol': 'SU(2) x C_ib'
                }
            ],
            'semidirect': [],
            'su2_subgroup': {
                'double_class': 'SU2',
                'improper_complements': [
                    {'double_class': 'S2', 'kind': 'direct', 'symbol': 'C_i'},
                    {'double_class': 'S2b', 'kind': 'direct', 'symbol': 'C_ib'}
                ],
                'index': 2,
                'symbol': 'SU(2)'
            }
        },
        'su2_subgroup': 'SU(2)',
        'symbol': 'Pin^-(3)',
        'symmetry_number': 'rotation/O3#/group/symmetry_number'
    },
    'invariants': {
        'binary': {
            'generators': [],
            'hilbert_series': {'denominator': [], 'numerator': [1]},
            'image': 'SU(2)',
            'relation': None
        },
        'molien': {
            'instances': [
                {
                    'dim': 2,
                    'hilbert_series': {'denominator': [], 'numerator': [1]},
                    'irrep': 'D^(1/2,+)',
                    'irrep_id': 'D1hg',
                    'twoJ': 1
                },
                {
                    'dim': 2,
                    'hilbert_series': {'denominator': [], 'numerator': [1]},
                    'irrep': 'D^(1/2,-)',
                    'irrep_id': 'D1hu',
                    'twoJ': 1
                },
                {
                    'dim': 4,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': 'D^(3/2,+)',
                    'irrep_id': 'D3hg',
                    'twoJ': 3
                },
                {
                    'dim': 4,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': 'D^(3/2,-)',
                    'irrep_id': 'D3hu',
                    'twoJ': 3
                },
                {
                    'dim': 6,
                    'hilbert_series': {
                        'denominator': [4, 8, 12],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'D^(5/2,+)',
                    'irrep_id': 'D5hg',
                    'twoJ': 5
                },
                {
                    'dim': 6,
                    'hilbert_series': {
                        'denominator': [4, 8, 12],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'D^(5/2,-)',
                    'irrep_id': 'D5hu',
                    'twoJ': 5
                },
                {
                    'dim': 8,
                    'hilbert_series': {
                        'denominator': [4, 8, 8, 12, 30],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 5, 0, 4, 0, 3, 0, 9, 0, 4, 0, 5, 0, 8, 0, 4, 0, 4, 0, 8, 0, 5, 0, 4, 0, 9, 0, 3, 0, 4, 0, 5, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'D^(7/2,+)',
                    'irrep_id': 'D7hg',
                    'twoJ': 7
                },
                {
                    'dim': 8,
                    'hilbert_series': {
                        'denominator': [4, 8, 8, 12, 30],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 5, 0, 4, 0, 3, 0, 9, 0, 4, 0, 5, 0, 8, 0, 4, 0, 4, 0, 8, 0, 5, 0, 4, 0, 9, 0, 3, 0, 4, 0, 5, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'D^(7/2,-)',
                    'irrep_id': 'D7hu',
                    'twoJ': 7
                }
            ],
            'levels': [],
            'twoJ_max': 7
        },
        'vector_pairs': 'rotation/O3#/invariants/vector_pairs'
    },
    'jj_configurations': {
        'levels': [
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['D^(1/2,+)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(1/2,+)', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 4,
                'kind': 'pseudoreal',
                'members': ['D^(3/2,+)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(3/2,+)', 'multiplicity': 1}]},
                    {
                        'n': 2,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1}
                        ]
                    },
                    {'n': 3, 'terms': [{'irrep': 'D^(3/2,+)', 'multiplicity': 1}]},
                    {'n': 4, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 6,
                'kind': 'pseudoreal',
                'members': ['D^(5/2,+)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(5/2,+)', 'multiplicity': 1}]},
                    {
                        'n': 2,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(4,+)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 3,
                        'terms': [
                            {'irrep': 'D^(3/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(5/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(9/2,+)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 4,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(4,+)', 'multiplicity': 1}
                        ]
                    },
                    {'n': 5, 'terms': [{'irrep': 'D^(5/2,+)', 'multiplicity': 1}]},
                    {'n': 6, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 8,
                'kind': 'pseudoreal',
                'members': ['D^(7/2,+)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(7/2,+)', 'multiplicity': 1}]},
                    {
                        'n': 2,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(4,+)', 'multiplicity': 1},
                            {'irrep': 'D^(6,+)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 3,
                        'terms': [
                            {'irrep': 'D^(3/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(5/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(7/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(9/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(11/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(15/2,+)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 4,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 2},
                            {'irrep': 'D^(4,+)', 'multiplicity': 2},
                            {'irrep': 'D^(5,+)', 'multiplicity': 1},
                            {'irrep': 'D^(6,+)', 'multiplicity': 1},
                            {'irrep': 'D^(8,+)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 5,
                        'terms': [
                            {'irrep': 'D^(3/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(5/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(7/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(9/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(11/2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(15/2,+)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 6,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(4,+)', 'multiplicity': 1},
                            {'irrep': 'D^(6,+)', 'multiplicity': 1}
                        ]
                    },
                    {'n': 7, 'terms': [{'irrep': 'D^(7/2,+)', 'multiplicity': 1}]},
                    {'n': 8, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['D^(1/2,-)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(1/2,-)', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 4,
                'kind': 'pseudoreal',
                'members': ['D^(3/2,-)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(3/2,-)', 'multiplicity': 1}]},
                    {
                        'n': 2,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1}
                        ]
                    },
                    {'n': 3, 'terms': [{'irrep': 'D^(3/2,-)', 'multiplicity': 1}]},
                    {'n': 4, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 6,
                'kind': 'pseudoreal',
                'members': ['D^(5/2,-)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(5/2,-)', 'multiplicity': 1}]},
                    {
                        'n': 2,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(4,+)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 3,
                        'terms': [
                            {'irrep': 'D^(3/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(5/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(9/2,-)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 4,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(4,+)', 'multiplicity': 1}
                        ]
                    },
                    {'n': 5, 'terms': [{'irrep': 'D^(5/2,-)', 'multiplicity': 1}]},
                    {'n': 6, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 8,
                'kind': 'pseudoreal',
                'members': ['D^(7/2,-)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(7/2,-)', 'multiplicity': 1}]},
                    {
                        'n': 2,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(4,+)', 'multiplicity': 1},
                            {'irrep': 'D^(6,+)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 3,
                        'terms': [
                            {'irrep': 'D^(3/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(5/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(7/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(9/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(11/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(15/2,-)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 4,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 2},
                            {'irrep': 'D^(4,+)', 'multiplicity': 2},
                            {'irrep': 'D^(5,+)', 'multiplicity': 1},
                            {'irrep': 'D^(6,+)', 'multiplicity': 1},
                            {'irrep': 'D^(8,+)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 5,
                        'terms': [
                            {'irrep': 'D^(3/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(5/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(7/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(9/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(11/2,-)', 'multiplicity': 1},
                            {'irrep': 'D^(15/2,-)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 6,
                        'terms': [
                            {'irrep': 'D^(0,+)', 'multiplicity': 1},
                            {'irrep': 'D^(2,+)', 'multiplicity': 1},
                            {'irrep': 'D^(4,+)', 'multiplicity': 1},
                            {'irrep': 'D^(6,+)', 'multiplicity': 1}
                        ]
                    },
                    {'n': 7, 'terms': [{'irrep': 'D^(7/2,-)', 'multiplicity': 1}]},
                    {'n': 8, 'terms': [{'irrep': 'D^(0,+)', 'multiplicity': 1}]}
                ]
            }
        ],
        'rule': 'Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)'
    },
    'level_couplings': {
        'condition_grammar': ['always', 'K even', 'K odd', 'K <= 2j', 'K > 2j'],
        'families': [
            {
                'family': 'Dhalfg',
                'from': '1/2',
                'index': 'j',
                'rules': {
                    'axial': [
                        {'condition': 'K even', 'count': 0},
                        {'condition': 'K odd, K <= 2j', 'count': 1},
                        {'condition': 'K odd, K > 2j', 'count': 0}
                    ],
                    'polar': [
                        {'condition': 'K even, K <= 2j', 'count': 1},
                        {'condition': 'K even, K > 2j', 'count': 0},
                        {'condition': 'K odd', 'count': 0}
                    ]
                }
            },
            {
                'family': 'Dhalfu',
                'from': '1/2',
                'index': 'j',
                'rules': {
                    'axial': [
                        {'condition': 'K even', 'count': 0},
                        {'condition': 'K odd, K <= 2j', 'count': 1},
                        {'condition': 'K odd, K > 2j', 'count': 0}
                    ],
                    'polar': [
                        {'condition': 'K even, K <= 2j', 'count': 1},
                        {'condition': 'K even, K > 2j', 'count': 0},
                        {'condition': 'K odd', 'count': 0}
                    ]
                }
            }
        ],
        'file': 'data/level_couplings/Pinminus3.json.gz',
        'levels': [
            {
                'alias': 'J_g = 1/2',
                'dimension': 2,
                'index': '1/2',
                'level': 'Dhalfg',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Dg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 0, 0]}, 'polar': {'count': [1, 0, 0, 0, 0]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [0, 1]},
                    'polar': {'denominator': [], 'numerator': [1]}
                }
            },
            {
                'alias': 'J_g = 3/2',
                'dimension': 4,
                'index': '3/2',
                'level': 'Dhalfg',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Dg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 0]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [0, 1, 0, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 0, 1]}
                }
            },
            {
                'alias': 'J_g = 5/2',
                'dimension': 6,
                'index': '5/2',
                'level': 'Dhalfg',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'Dg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 0, 1, 0, 1]}
                }
            },
            {
                'alias': 'J_g = 7/2',
                'dimension': 8,
                'index': '7/2',
                'level': 'Dhalfg',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '6', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '7', 'irrep': 'Dg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1, 0, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
                }
            },
            {
                'alias': 'J_u = 1/2',
                'dimension': 2,
                'index': '1/2',
                'level': 'Dhalfu',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Dg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 0, 0]}, 'polar': {'count': [1, 0, 0, 0, 0]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [0, 1]},
                    'polar': {'denominator': [], 'numerator': [1]}
                }
            },
            {
                'alias': 'J_u = 3/2',
                'dimension': 4,
                'index': '3/2',
                'level': 'Dhalfu',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Dg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 0]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [0, 1, 0, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 0, 1]}
                }
            },
            {
                'alias': 'J_u = 5/2',
                'dimension': 6,
                'index': '5/2',
                'level': 'Dhalfu',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'Dg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 0, 1, 0, 1]}
                }
            },
            {
                'alias': 'J_u = 7/2',
                'dimension': 8,
                'index': '7/2',
                'level': 'Dhalfu',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '6', 'irrep': 'Dg', 'multiplicity': 1},
                        {'index': '7', 'irrep': 'Dg', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [2]}
                },
                'rows': {'axial': {'count': [0, 1, 0, 1, 0]}, 'polar': {'count': [1, 0, 1, 0, 1]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [0, 1, 0, 1, 0, 1, 0, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
                }
            }
        ],
        'symbols': {'index': 'j', 'rank': 'K'}
    },
    'orbit_space': 'rotation/O3#/orbit_space',
    'schema': 'point-group-atlas/double/group-continuous/1',
    'spin_orbit_levels': {
        'levels': [
            {
                'orbital': 'D^(0,+)',
                'terms': [{'irrep': 'D^(1/2,+)', 'irrep_id': 'D1hg', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': 'D^(0,+)',
                'terms': [{'irrep': 'D^(1,+)', 'multiplicity': 1}],
                'twoS': 2
            },
            {
                'orbital': 'D^(0,+)',
                'terms': [{'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1}],
                'twoS': 3
            },
            {
                'orbital': 'D^(0,+)',
                'terms': [{'irrep': 'D^(2,+)', 'multiplicity': 1}],
                'twoS': 4
            },
            {
                'orbital': 'D^(0,+)',
                'terms': [{'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1}],
                'twoS': 5
            },
            {
                'orbital': 'D^(0,+)',
                'terms': [{'irrep': 'D^(3,+)', 'multiplicity': 1}],
                'twoS': 6
            },
            {
                'orbital': 'D^(0,+)',
                'terms': [{'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1}],
                'twoS': 7
            },
            {
                'orbital': 'D^(1,+)',
                'terms': [
                    {'irrep': 'D^(1/2,+)', 'irrep_id': 'D1hg', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'D^(1,+)',
                'terms': [
                    {'irrep': 'D^(0,+)', 'multiplicity': 1},
                    {'irrep': 'D^(1,+)', 'multiplicity': 1},
                    {'irrep': 'D^(2,+)', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'D^(1,+)',
                'terms': [
                    {'irrep': 'D^(1/2,+)', 'irrep_id': 'D1hg', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'D^(1,+)',
                'terms': [
                    {'irrep': 'D^(1,+)', 'multiplicity': 1},
                    {'irrep': 'D^(2,+)', 'multiplicity': 1},
                    {'irrep': 'D^(3,+)', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'D^(1,+)',
                'terms': [
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'D^(1,+)',
                'terms': [
                    {'irrep': 'D^(2,+)', 'multiplicity': 1},
                    {'irrep': 'D^(3,+)', 'multiplicity': 1},
                    {'irrep': 'D^(4,+)', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'D^(1,+)',
                'terms': [
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,+)', 'irrep_id': 'D9hg', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'D^(2,+)',
                'terms': [
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'D^(2,+)',
                'terms': [
                    {'irrep': 'D^(1,+)', 'multiplicity': 1},
                    {'irrep': 'D^(2,+)', 'multiplicity': 1},
                    {'irrep': 'D^(3,+)', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'D^(2,+)',
                'terms': [
                    {'irrep': 'D^(1/2,+)', 'irrep_id': 'D1hg', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'D^(2,+)',
                'terms': [
                    {'irrep': 'D^(0,+)', 'multiplicity': 1},
                    {'irrep': 'D^(1,+)', 'multiplicity': 1},
                    {'irrep': 'D^(2,+)', 'multiplicity': 1},
                    {'irrep': 'D^(3,+)', 'multiplicity': 1},
                    {'irrep': 'D^(4,+)', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'D^(2,+)',
                'terms': [
                    {'irrep': 'D^(1/2,+)', 'irrep_id': 'D1hg', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,+)', 'irrep_id': 'D9hg', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'D^(2,+)',
                'terms': [
                    {'irrep': 'D^(1,+)', 'multiplicity': 1},
                    {'irrep': 'D^(2,+)', 'multiplicity': 1},
                    {'irrep': 'D^(3,+)', 'multiplicity': 1},
                    {'irrep': 'D^(4,+)', 'multiplicity': 1},
                    {'irrep': 'D^(5,+)', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'D^(2,+)',
                'terms': [
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,+)', 'irrep_id': 'D9hg', 'multiplicity': 1},
                    {'irrep': 'D^(11/2,+)', 'irrep_id': 'D11hg', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'D^(3,+)',
                'terms': [
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'D^(3,+)',
                'terms': [
                    {'irrep': 'D^(2,+)', 'multiplicity': 1},
                    {'irrep': 'D^(3,+)', 'multiplicity': 1},
                    {'irrep': 'D^(4,+)', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'D^(3,+)',
                'terms': [
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,+)', 'irrep_id': 'D9hg', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'D^(3,+)',
                'terms': [
                    {'irrep': 'D^(1,+)', 'multiplicity': 1},
                    {'irrep': 'D^(2,+)', 'multiplicity': 1},
                    {'irrep': 'D^(3,+)', 'multiplicity': 1},
                    {'irrep': 'D^(4,+)', 'multiplicity': 1},
                    {'irrep': 'D^(5,+)', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'D^(3,+)',
                'terms': [
                    {'irrep': 'D^(1/2,+)', 'irrep_id': 'D1hg', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,+)', 'irrep_id': 'D9hg', 'multiplicity': 1},
                    {'irrep': 'D^(11/2,+)', 'irrep_id': 'D11hg', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'D^(3,+)',
                'terms': [
                    {'irrep': 'D^(0,+)', 'multiplicity': 1},
                    {'irrep': 'D^(1,+)', 'multiplicity': 1},
                    {'irrep': 'D^(2,+)', 'multiplicity': 1},
                    {'irrep': 'D^(3,+)', 'multiplicity': 1},
                    {'irrep': 'D^(4,+)', 'multiplicity': 1},
                    {'irrep': 'D^(5,+)', 'multiplicity': 1},
                    {'irrep': 'D^(6,+)', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'D^(3,+)',
                'terms': [
                    {'irrep': 'D^(1/2,+)', 'irrep_id': 'D1hg', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,+)', 'irrep_id': 'D9hg', 'multiplicity': 1},
                    {'irrep': 'D^(11/2,+)', 'irrep_id': 'D11hg', 'multiplicity': 1},
                    {'irrep': 'D^(13/2,+)', 'irrep_id': 'D13hg', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'D^(0,-)',
                'terms': [{'irrep': 'D^(1/2,-)', 'irrep_id': 'D1hu', 'multiplicity': 1}],
                'twoS': 1
            },
            {
                'orbital': 'D^(0,-)',
                'terms': [{'irrep': 'D^(1,-)', 'multiplicity': 1}],
                'twoS': 2
            },
            {
                'orbital': 'D^(0,-)',
                'terms': [{'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1}],
                'twoS': 3
            },
            {
                'orbital': 'D^(0,-)',
                'terms': [{'irrep': 'D^(2,-)', 'multiplicity': 1}],
                'twoS': 4
            },
            {
                'orbital': 'D^(0,-)',
                'terms': [{'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1}],
                'twoS': 5
            },
            {
                'orbital': 'D^(0,-)',
                'terms': [{'irrep': 'D^(3,-)', 'multiplicity': 1}],
                'twoS': 6
            },
            {
                'orbital': 'D^(0,-)',
                'terms': [{'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1}],
                'twoS': 7
            },
            {
                'orbital': 'D^(1,-)',
                'terms': [
                    {'irrep': 'D^(1/2,-)', 'irrep_id': 'D1hu', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'D^(1,-)',
                'terms': [
                    {'irrep': 'D^(0,-)', 'multiplicity': 1},
                    {'irrep': 'D^(1,-)', 'multiplicity': 1},
                    {'irrep': 'D^(2,-)', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'D^(1,-)',
                'terms': [
                    {'irrep': 'D^(1/2,-)', 'irrep_id': 'D1hu', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'D^(1,-)',
                'terms': [
                    {'irrep': 'D^(1,-)', 'multiplicity': 1},
                    {'irrep': 'D^(2,-)', 'multiplicity': 1},
                    {'irrep': 'D^(3,-)', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'D^(1,-)',
                'terms': [
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'D^(1,-)',
                'terms': [
                    {'irrep': 'D^(2,-)', 'multiplicity': 1},
                    {'irrep': 'D^(3,-)', 'multiplicity': 1},
                    {'irrep': 'D^(4,-)', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'D^(1,-)',
                'terms': [
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,-)', 'irrep_id': 'D9hu', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'D^(2,-)',
                'terms': [
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'D^(2,-)',
                'terms': [
                    {'irrep': 'D^(1,-)', 'multiplicity': 1},
                    {'irrep': 'D^(2,-)', 'multiplicity': 1},
                    {'irrep': 'D^(3,-)', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'D^(2,-)',
                'terms': [
                    {'irrep': 'D^(1/2,-)', 'irrep_id': 'D1hu', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'D^(2,-)',
                'terms': [
                    {'irrep': 'D^(0,-)', 'multiplicity': 1},
                    {'irrep': 'D^(1,-)', 'multiplicity': 1},
                    {'irrep': 'D^(2,-)', 'multiplicity': 1},
                    {'irrep': 'D^(3,-)', 'multiplicity': 1},
                    {'irrep': 'D^(4,-)', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'D^(2,-)',
                'terms': [
                    {'irrep': 'D^(1/2,-)', 'irrep_id': 'D1hu', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,-)', 'irrep_id': 'D9hu', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'D^(2,-)',
                'terms': [
                    {'irrep': 'D^(1,-)', 'multiplicity': 1},
                    {'irrep': 'D^(2,-)', 'multiplicity': 1},
                    {'irrep': 'D^(3,-)', 'multiplicity': 1},
                    {'irrep': 'D^(4,-)', 'multiplicity': 1},
                    {'irrep': 'D^(5,-)', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'D^(2,-)',
                'terms': [
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,-)', 'irrep_id': 'D9hu', 'multiplicity': 1},
                    {'irrep': 'D^(11/2,-)', 'irrep_id': 'D11hu', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'D^(3,-)',
                'terms': [
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'D^(3,-)',
                'terms': [
                    {'irrep': 'D^(2,-)', 'multiplicity': 1},
                    {'irrep': 'D^(3,-)', 'multiplicity': 1},
                    {'irrep': 'D^(4,-)', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'D^(3,-)',
                'terms': [
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,-)', 'irrep_id': 'D9hu', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'D^(3,-)',
                'terms': [
                    {'irrep': 'D^(1,-)', 'multiplicity': 1},
                    {'irrep': 'D^(2,-)', 'multiplicity': 1},
                    {'irrep': 'D^(3,-)', 'multiplicity': 1},
                    {'irrep': 'D^(4,-)', 'multiplicity': 1},
                    {'irrep': 'D^(5,-)', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'D^(3,-)',
                'terms': [
                    {'irrep': 'D^(1/2,-)', 'irrep_id': 'D1hu', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,-)', 'irrep_id': 'D9hu', 'multiplicity': 1},
                    {'irrep': 'D^(11/2,-)', 'irrep_id': 'D11hu', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'D^(3,-)',
                'terms': [
                    {'irrep': 'D^(0,-)', 'multiplicity': 1},
                    {'irrep': 'D^(1,-)', 'multiplicity': 1},
                    {'irrep': 'D^(2,-)', 'multiplicity': 1},
                    {'irrep': 'D^(3,-)', 'multiplicity': 1},
                    {'irrep': 'D^(4,-)', 'multiplicity': 1},
                    {'irrep': 'D^(5,-)', 'multiplicity': 1},
                    {'irrep': 'D^(6,-)', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'D^(3,-)',
                'terms': [
                    {'irrep': 'D^(1/2,-)', 'irrep_id': 'D1hu', 'multiplicity': 1},
                    {'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1},
                    {'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1},
                    {'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1},
                    {'irrep': 'D^(9/2,-)', 'irrep_id': 'D9hu', 'multiplicity': 1},
                    {'irrep': 'D^(11/2,-)', 'irrep_id': 'D11hu', 'multiplicity': 1},
                    {'irrep': 'D^(13/2,-)', 'irrep_id': 'D13hu', 'multiplicity': 1}
                ],
                'twoS': 7
            }
        ],
        'twoS_range': [1, 7]
    },
    'spin_orbitals': {
        'form': 'jj',
        'parity_rule': "the states of SU2's spin_orbitals: |l j m> carries D^(j,(-1)^l) of Pin^-(3), the parity of the orbital",
        'shells': 'double/SU2#/spin_orbitals/shells'
    },
    'subduction_basis': {
        'allowed_m': {
            'families': [
                {
                    'family': 'Dhalfg',
                    'label_template': 'D^(j,+)',
                    'parity': 1,
                    'twoM': '2j, 2j-2, ..., -2j'
                },
                {
                    'family': 'Dhalfu',
                    'label_template': 'D^(j,-)',
                    'parity': -1,
                    'twoM': '2j, 2j-2, ..., -2j'
                }
            ]
        },
        'closed_form': {
            'cases': [
                {
                    'case': 'every J',
                    'dim': '2J+1',
                    'kind': 'all_kets',
                    'vectors': 'mu = J - m + 1: |J,m>, m = J, J-1, ..., -J'
                }
            ],
            'multiplicity': [
                {
                    'family': 'Dhalfg',
                    'label_template': 'D^(j,+)',
                    'multiplicity': '1 at p = +1, 0 at p = -1'
                },
                {
                    'family': 'Dhalfu',
                    'label_template': 'D^(j,-)',
                    'multiplicity': '0 at p = +1, 1 at p = -1'
                }
            ],
            'parity_rule': 'D^(J,-1)|2G = (D^(J,+1)|2G) (x) det: at parity -1 a block keeps its kets and partners, its label g becomes u',
            'structure_theorem': 'D^(J,p)|SU(2) = D^(J) (Pin^-(3): D^(J,p)): the 2J+1 kets |J,m> are the partners of one block, mu = J - m + 1'
        },
        'enumerated': {
            'block_count': 11,
            'blocks': [
                {
                    'dim': 2,
                    'irrep': 'D^(1/2,+)',
                    'irrep_id': 'D1hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 1,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 2}
                    ]
                },
                {
                    'dim': 4,
                    'irrep': 'D^(3/2,+)',
                    'irrep_id': 'D3hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 3,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 4}
                    ]
                },
                {
                    'dim': 6,
                    'irrep': 'D^(5/2,+)',
                    'irrep_id': 'D5hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 5,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 6}
                    ]
                },
                {
                    'dim': 8,
                    'irrep': 'D^(7/2,+)',
                    'irrep_id': 'D7hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 7,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 8}
                    ]
                },
                {
                    'dim': 10,
                    'irrep': 'D^(9/2,+)',
                    'irrep_id': 'D9hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 9,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 8},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 9},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 10}
                    ]
                },
                {
                    'dim': 12,
                    'irrep': 'D^(11/2,+)',
                    'irrep_id': 'D11hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 11,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 8},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 9},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 10},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 11},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 12}
                    ]
                },
                {
                    'dim': 14,
                    'irrep': 'D^(13/2,+)',
                    'irrep_id': 'D13hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 13,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 8},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 9},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 10},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 11},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 12},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 13},
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 14}
                    ]
                },
                {
                    'dim': 16,
                    'irrep': 'D^(15/2,+)',
                    'irrep_id': 'D15hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 15,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 8},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 9},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 10},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 11},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 12},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 13},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 14},
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 15},
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 16}
                    ]
                },
                {
                    'dim': 18,
                    'irrep': 'D^(17/2,+)',
                    'irrep_id': 'D17hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 17,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 8},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 9},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 10},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 11},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 12},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 13},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 14},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 15},
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 16},
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 17},
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 18}
                    ]
                },
                {
                    'dim': 20,
                    'irrep': 'D^(19/2,+)',
                    'irrep_id': 'D19hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 19,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 8},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 9},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 10},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 11},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 12},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 13},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 14},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 15},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 16},
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 17},
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 18},
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 19},
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 20}
                    ]
                },
                {
                    'dim': 22,
                    'irrep': 'D^(21/2,+)',
                    'irrep_id': 'D21hg',
                    'kappa': 1,
                    'kind': 'all_kets',
                    'twoJ': 21,
                    'vectors': [
                        {'components': [{'e': Rational(1,1), 'twoM': 21}], 'mu': 1},
                        {'components': [{'e': Rational(1,1), 'twoM': 19}], 'mu': 2},
                        {'components': [{'e': Rational(1,1), 'twoM': 17}], 'mu': 3},
                        {'components': [{'e': Rational(1,1), 'twoM': 15}], 'mu': 4},
                        {'components': [{'e': Rational(1,1), 'twoM': 13}], 'mu': 5},
                        {'components': [{'e': Rational(1,1), 'twoM': 11}], 'mu': 6},
                        {'components': [{'e': Rational(1,1), 'twoM': 9}], 'mu': 7},
                        {'components': [{'e': Rational(1,1), 'twoM': 7}], 'mu': 8},
                        {'components': [{'e': Rational(1,1), 'twoM': 5}], 'mu': 9},
                        {'components': [{'e': Rational(1,1), 'twoM': 3}], 'mu': 10},
                        {'components': [{'e': Rational(1,1), 'twoM': 1}], 'mu': 11},
                        {'components': [{'e': Rational(1,1), 'twoM': -1}], 'mu': 12},
                        {'components': [{'e': Rational(1,1), 'twoM': -3}], 'mu': 13},
                        {'components': [{'e': Rational(1,1), 'twoM': -5}], 'mu': 14},
                        {'components': [{'e': Rational(1,1), 'twoM': -7}], 'mu': 15},
                        {'components': [{'e': Rational(1,1), 'twoM': -9}], 'mu': 16},
                        {'components': [{'e': Rational(1,1), 'twoM': -11}], 'mu': 17},
                        {'components': [{'e': Rational(1,1), 'twoM': -13}], 'mu': 18},
                        {'components': [{'e': Rational(1,1), 'twoM': -15}], 'mu': 19},
                        {'components': [{'e': Rational(1,1), 'twoM': -17}], 'mu': 20},
                        {'components': [{'e': Rational(1,1), 'twoM': -19}], 'mu': 21},
                        {'components': [{'e': Rational(1,1), 'twoM': -21}], 'mu': 22}
                    ]
                }
            ],
            'twoJ_max': 21,
            'twoJ_min': 1,
            'vector_count': 132
        },
        'generating_function': {
            'families': [
                {
                    'denominator': [],
                    'family': 'Dhalfg',
                    'label_template': 'D^(j,+)',
                    'numerator': 't^(2j)',
                    'parity': 1
                },
                {
                    'denominator': [],
                    'family': 'Dhalfu',
                    'label_template': 'D^(j,-)',
                    'numerator': 't^(2j)',
                    'parity': -1
                }
            ]
        },
        'integer_J': 'rotation/O3#/subduction_basis',
        'status': 'closed-form'
    },
    'subduction_parent': {
        'domain': 'half-integer J',
        'instances': [
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(1/2,+)', 'irrep_id': 'D1hg', 'multiplicity': 1}],
                'twoJ': 1
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(1/2,-)', 'irrep_id': 'D1hu', 'multiplicity': 1}],
                'twoJ': 1
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(3/2,+)', 'irrep_id': 'D3hg', 'multiplicity': 1}],
                'twoJ': 3
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(3/2,-)', 'irrep_id': 'D3hu', 'multiplicity': 1}],
                'twoJ': 3
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(5/2,+)', 'irrep_id': 'D5hg', 'multiplicity': 1}],
                'twoJ': 5
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(5/2,-)', 'irrep_id': 'D5hu', 'multiplicity': 1}],
                'twoJ': 5
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(7/2,+)', 'irrep_id': 'D7hg', 'multiplicity': 1}],
                'twoJ': 7
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(7/2,-)', 'irrep_id': 'D7hu', 'multiplicity': 1}],
                'twoJ': 7
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(9/2,+)', 'irrep_id': 'D9hg', 'multiplicity': 1}],
                'twoJ': 9
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(9/2,-)', 'irrep_id': 'D9hu', 'multiplicity': 1}],
                'twoJ': 9
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(11/2,+)', 'irrep_id': 'D11hg', 'multiplicity': 1}],
                'twoJ': 11
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(11/2,-)', 'irrep_id': 'D11hu', 'multiplicity': 1}],
                'twoJ': 11
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(13/2,+)', 'irrep_id': 'D13hg', 'multiplicity': 1}],
                'twoJ': 13
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(13/2,-)', 'irrep_id': 'D13hu', 'multiplicity': 1}],
                'twoJ': 13
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(15/2,+)', 'irrep_id': 'D15hg', 'multiplicity': 1}],
                'twoJ': 15
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(15/2,-)', 'irrep_id': 'D15hu', 'multiplicity': 1}],
                'twoJ': 15
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(17/2,+)', 'irrep_id': 'D17hg', 'multiplicity': 1}],
                'twoJ': 17
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(17/2,-)', 'irrep_id': 'D17hu', 'multiplicity': 1}],
                'twoJ': 17
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(19/2,+)', 'irrep_id': 'D19hg', 'multiplicity': 1}],
                'twoJ': 19
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(19/2,-)', 'irrep_id': 'D19hu', 'multiplicity': 1}],
                'twoJ': 19
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(21/2,+)', 'irrep_id': 'D21hg', 'multiplicity': 1}],
                'twoJ': 21
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(21/2,-)', 'irrep_id': 'D21hu', 'multiplicity': 1}],
                'twoJ': 21
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(23/2,+)', 'irrep_id': 'D23hg', 'multiplicity': 1}],
                'twoJ': 23
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(23/2,-)', 'irrep_id': 'D23hu', 'multiplicity': 1}],
                'twoJ': 23
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(25/2,+)', 'irrep_id': 'D25hg', 'multiplicity': 1}],
                'twoJ': 25
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(25/2,-)', 'irrep_id': 'D25hu', 'multiplicity': 1}],
                'twoJ': 25
            }
        ],
        'integer_J': 'rotation/O3#/subduction_o3',
        'rule': 'D^(J,p) | Pin^-(3) = D^(J,p)',
        'twoJ_range': [1, 25]
    },
    'subduction_rules': {
        'continuous': [
            {
                'cases': [{'if': 'm > 0', 'terms': ['1E_{m}']}, {'if': 'm < 0', 'terms': ['2E_{-m}']}],
                'generating_function': {
                    'families': [
                        {
                            'denominator': [2],
                            'family': '1Eh',
                            'label_template': '1E_n',
                            'numerator': 't^(2n)'
                        },
                        {
                            'denominator': [2],
                            'family': '2Eh',
                            'label_template': '2E_n',
                            'numerator': 't^(2n)'
                        }
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'subgroup': {'double_class': '2Cinf', 'symbol': '2C_inf'},
                'sum': {'from': '-J', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J,p) | 2C_inf = sum_{n=1/2..J} (1E_n + 2E_n) for both p'
            },
            {
                'cases': [{'if': 'm > 0', 'terms': ['1E_{m}']}, {'if': 'm < 0', 'terms': ['2E_{-m}']}],
                'generating_function': {
                    'families': [
                        {
                            'denominator': [2],
                            'family': '1Ehg',
                            'label_template': '1E_n,g',
                            'numerator': 't^(2n)'
                        },
                        {
                            'denominator': [2],
                            'family': '2Ehg',
                            'label_template': '2E_n,g',
                            'numerator': 't^(2n)'
                        },
                        {'denominator': [], 'family': '1Ehu', 'label_template': '1E_n,u', 'numerator': '0'},
                        {'denominator': [], 'family': '2Ehu', 'label_template': '2E_n,u', 'numerator': '0'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'subgroup': {'double_class': '2Cinfh', 'symbol': '2C_infh'},
                'sum': {'from': '-J', 'symbol': 'm', 'to': 'J'},
                'tag': {'by': 'p', 'minus': 'u', 'plus': 'g'},
                'text': 'D^(J,p) | 2C_infh = sum_{n=1/2..J} (1E_n,x + 2E_n,x), x = g if p = +1, u if p = -1'
            },
            {
                'cases': [{'if': 'm > 0', 'terms': ['E_{m}']}],
                'generating_function': {
                    'families': [
                        {'denominator': [2], 'family': 'Eh', 'label_template': 'E_n', 'numerator': 't^(2n)'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'subgroup': {'double_class': '2Cinfv', 'symbol': '2C_infv'},
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J,p) | 2C_infv = sum_{n=1/2..J} E_n for both p'
            },
            {
                'cases': [{'if': 'm > 0', 'terms': ['E_{m}']}],
                'generating_function': {
                    'families': [
                        {'denominator': [2], 'family': 'Eh', 'label_template': 'E_n', 'numerator': 't^(2n)'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'subgroup': {'double_class': '2Dinf', 'symbol': '2D_inf'},
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J,p) | 2D_inf = sum_{n=1/2..J} E_n for both p'
            },
            {
                'cases': [{'if': 'm > 0', 'terms': ['E_{m}']}],
                'generating_function': {
                    'families': [
                        {
                            'denominator': [2],
                            'family': 'Ehg',
                            'label_template': 'E_n,g',
                            'numerator': 't^(2n)'
                        },
                        {'denominator': [], 'family': 'Ehu', 'label_template': 'E_n,u', 'numerator': '0'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'subgroup': {'double_class': '2Dinfh', 'symbol': '2D_infh'},
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'tag': {'by': 'p', 'minus': 'u', 'plus': 'g'},
                'text': 'D^(J,p) | 2D_infh = sum_{n=1/2..J} E_n,x, x = g if p = +1, u if p = -1'
            },
            {
                'subgroup': {'double_class': 'SU2', 'symbol': 'SU(2)'},
                'terms': ['D^(J)'],
                'text': 'D^(J,p) | SU(2) = D^(J) for both p'
            }
        ],
        'count': {'continuous': 6, 'exceptional': 7, 'families': 11},
        'exceptional': [
            {
                'generating_function': 'double/2T#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2T', 'order': 24, 'symbol': '2T'}
            },
            {
                'generating_function': 'double/2Th#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2Th', 'order': 48, 'symbol': '2T_h'}
            },
            {
                'generating_function': 'double/2Td#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2Td', 'order': 48, 'symbol': '2T_d'}
            },
            {
                'generating_function': 'double/2O#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2O', 'order': 48, 'symbol': '2O'}
            },
            {
                'generating_function': 'double/2Oh#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2Oh', 'order': 96, 'symbol': '2O_h'}
            },
            {
                'generating_function': 'double/2I#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2I', 'order': 120, 'symbol': '2I'}
            },
            {
                'generating_function': 'double/2Ih#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2Ih', 'order': 240, 'symbol': '2I_h'}
            }
        ],
        'families': [
            {
                'N': 'every',
                'N_min': 1,
                'cases': [
                    {'if': '0 < q < N/2', 'terms': ['1E_{q}']},
                    {'if': 'q = N/2', 'terms': ['A_{N/2}']},
                    {'if': 'N/2 < q < N', 'terms': ['2E_{N-q}']}
                ],
                'family': 'Cn',
                'generating_function': {
                    'denominator': ['2', '2N'],
                    'numerators': [
                        {'if': '0 < k < N/2', 'irrep': '1E_{k}', 'numerator': 't^(2k) + t^(2N-2k)'},
                        {'if': 'N odd', 'irrep': 'A_{N/2}', 'numerator': '2*t^N'},
                        {'if': '0 < k < N/2', 'irrep': '2E_{k}', 'numerator': 't^(2k) + t^(2N-2k)'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm mod N',
                'sum': {'from': '-J', 'symbol': 'm', 'to': 'J'},
                'text': "D^(J,p) | 2C_N = SU(2)'s rule for both p"
            },
            {
                'N': 'odd',
                'N_min': 1,
                'cases': [
                    {'if': '0 < q < N/2', 'terms': ['1E_{q}']},
                    {'if': 'q = N/2', 'terms': ['A_{N/2}']},
                    {'if': 'N/2 < q < N', 'terms': ['2E_{N-q}']}
                ],
                'family': 'S2n',
                'generating_function': {
                    'denominator': ['2', '2N'],
                    'numerators': [
                        {'if': '0 < k < N/2', 'irrep': '1E_{k},g', 'numerator': 't^(2k) + t^(2N-2k)'},
                        {'if': 'N odd', 'irrep': 'A_{N/2},g', 'numerator': '2*t^N'},
                        {'if': '0 < k < N/2', 'irrep': '2E_{k},g', 'numerator': 't^(2k) + t^(2N-2k)'},
                        {'if': '0 < k < N/2', 'irrep': '1E_{k},u', 'numerator': '0'},
                        {'if': 'N odd', 'irrep': 'A_{N/2},u', 'numerator': '0'},
                        {'if': '0 < k < N/2', 'irrep': '2E_{k},u', 'numerator': '0'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm mod N',
                'sum': {'from': '-J', 'symbol': 'm', 'to': 'J'},
                'tag': {'by': 'p', 'minus': 'u', 'plus': 'g'},
                'text': 'D^(J,p) | 2S_2N (N odd) = sum_{m=-J..J} G(q),x, q = m mod N, G(q) as for 2C_N, x = g if p = +1, u if p = -1'
            },
            {
                'N': 'even',
                'N_min': 2,
                'cases': [
                    {'if': 'q mod N < N/2', 'terms': ['1E_{min(q, 2N-q)}']},
                    {'if': 'q mod N > N/2', 'terms': ['2E_{min(q, 2N-q)}']}
                ],
                'family': 'S2n',
                'generating_function': {
                    'denominator': ['2', '4N'],
                    'numerators': [
                        {'if': '0 < k < N', 'irrep': '1E_{k}', 'numerator': 't^(2k) + t^(4N-2k)'},
                        {'if': '0 < k < N', 'irrep': '2E_{k}', 'numerator': 't^(2k) + t^(4N-2k)'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm + N[p = -1] mod 2N',
                'sum': {'from': '-J', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J,p) | 2S_2N (N even) = sum_{m=-J..J} G, q = m + N[p = -1] mod 2N; G = 1E_{min(q,2N-q)} if q mod N < N/2, 2E_{min(q,2N-q)} if q mod N > N/2'
            },
            {
                'N': 'odd',
                'N_min': 1,
                'cases': [{'if': 'always', 'terms': ['E_{min(q, 2N-q)}']}],
                'family': 'Cnh',
                'generating_function': {
                    'denominator': ['2', '4N'],
                    'numerators': [
                        {'if': '0 < k < N', 'irrep': "E_{k}'", 'numerator': 't^(2k) + t^(4N-2k)'},
                        {'if': '0 < k < N', 'irrep': "E_{k}''", 'numerator': 't^(2k) + t^(4N-2k)'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm + N[p = -1] mod 2N',
                'sum': {'from': '-J', 'symbol': 'm', 'to': 'J'},
                'tag': {'by': 'p(-1)^(m-1/2)', 'minus': "''", 'plus': "'"},
                'text': "D^(J,p) | 2C_Nh (N odd) = sum_{m=-J..J} E_{min(q,2N-q)}x, q = m + N[p = -1] mod 2N, x = ' if p (-1)^(m-1/2) = +1, '' if it is -1"
            },
            {
                'N': 'even',
                'N_min': 2,
                'cases': [
                    {'if': '0 < q < N/2', 'terms': ['1E_{q}']},
                    {'if': 'N/2 < q < N', 'terms': ['2E_{N-q}']}
                ],
                'family': 'Cnh',
                'generating_function': {
                    'denominator': ['2', '2N'],
                    'numerators': [
                        {'if': '0 < k < N/2', 'irrep': '1E_{k},g', 'numerator': 't^(2k) + t^(2N-2k)'},
                        {'if': '0 < k < N/2', 'irrep': '2E_{k},g', 'numerator': 't^(2k) + t^(2N-2k)'},
                        {'if': '0 < k < N/2', 'irrep': '1E_{k},u', 'numerator': '0'},
                        {'if': '0 < k < N/2', 'irrep': '2E_{k},u', 'numerator': '0'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm mod N',
                'sum': {'from': '-J', 'symbol': 'm', 'to': 'J'},
                'tag': {'by': 'p', 'minus': 'u', 'plus': 'g'},
                'text': 'D^(J,p) | 2C_Nh (N even) = sum_{m=-J..J} G(q),x, q = m mod N, G(q) as for 2C_N, x = g if p = +1, u if p = -1'
            },
            {
                'N': 'every',
                'N_min': 1,
                'cases': [
                    {'if': 'q != N/2', 'terms': ['E_{min(q, N-q)}']},
                    {'if': 'q = N/2', 'terms': ['1E_{N/2}', '2E_{N/2}']}
                ],
                'family': 'Cnv',
                'generating_function': {
                    'denominator': ['2', '2N'],
                    'numerators': [
                        {'if': '0 < k < N/2', 'irrep': 'E_{k}', 'numerator': 't^(2k) + t^(2N-2k)'},
                        {'if': 'N odd', 'irrep': '1E_{N/2}', 'numerator': 't^N'},
                        {'if': 'N odd', 'irrep': '2E_{N/2}', 'numerator': 't^N'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm mod N',
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J,p) | 2C_Nv = sum_{m=1/2..J} G(q), q = m mod N, G(q) as for 2D_N, for both p'
            },
            {
                'N': 'every',
                'N_min': 2,
                'cases': [
                    {'if': 'q != N/2', 'terms': ['E_{min(q, N-q)}']},
                    {'if': 'q = N/2', 'terms': ['1E_{N/2}', '2E_{N/2}']}
                ],
                'family': 'Dn',
                'generating_function': {
                    'denominator': ['2', '2N'],
                    'numerators': [
                        {'if': '0 < k < N/2', 'irrep': 'E_{k}', 'numerator': 't^(2k) + t^(2N-2k)'},
                        {'if': 'N odd', 'irrep': '1E_{N/2}', 'numerator': 't^N'},
                        {'if': 'N odd', 'irrep': '2E_{N/2}', 'numerator': 't^N'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm mod N',
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'text': "D^(J,p) | 2D_N = SU(2)'s rule for both p"
            },
            {
                'N': 'odd',
                'N_min': 1,
                'cases': [{'if': 'always', 'terms': ['E_{min(q, 2N-q)}']}],
                'family': 'Dnh',
                'generating_function': {
                    'denominator': ['2', '4N'],
                    'numerators': [{'if': '0 < k < N', 'irrep': 'E_{k}', 'numerator': 't^(2k) + t^(4N-2k)'}],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm + N[p = -1] mod 2N',
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J,p) | 2D_Nh (N odd) = sum_{m=1/2..J} E_{min(q,2N-q)}, q = m + N[p = -1] mod 2N'
            },
            {
                'N': 'even',
                'N_min': 2,
                'cases': [{'if': 'always', 'terms': ['E_{min(q, N-q)}']}],
                'family': 'Dnh',
                'generating_function': {
                    'denominator': ['2', '2N'],
                    'numerators': [
                        {'if': '0 < k < N/2', 'irrep': 'E_{k},g', 'numerator': 't^(2k) + t^(2N-2k)'},
                        {'if': '0 < k < N/2', 'irrep': 'E_{k},u', 'numerator': '0'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm mod N',
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'tag': {'by': 'p', 'minus': 'u', 'plus': 'g'},
                'text': "D^(J,p) | 2D_Nh (N even) = 2D_N's terms, each with ,g if p = +1, ,u if p = -1"
            },
            {
                'N': 'odd',
                'N_min': 1,
                'cases': [
                    {'if': 'q != N/2', 'terms': ['E_{min(q, N-q)}']},
                    {'if': 'q = N/2', 'terms': ['1E_{N/2}', '2E_{N/2}']}
                ],
                'family': 'Dnd',
                'generating_function': {
                    'denominator': ['2', '2N'],
                    'numerators': [
                        {'if': '0 < k < N/2', 'irrep': 'E_{k},g', 'numerator': 't^(2k) + t^(2N-2k)'},
                        {'if': 'N odd', 'irrep': '1E_{N/2},g', 'numerator': 't^N'},
                        {'if': 'N odd', 'irrep': '2E_{N/2},g', 'numerator': 't^N'},
                        {'if': '0 < k < N/2', 'irrep': 'E_{k},u', 'numerator': '0'},
                        {'if': 'N odd', 'irrep': '1E_{N/2},u', 'numerator': '0'},
                        {'if': 'N odd', 'irrep': '2E_{N/2},u', 'numerator': '0'}
                    ],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm mod N',
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'tag': {'by': 'p', 'minus': 'u', 'plus': 'g'},
                'text': "D^(J,p) | 2D_Nd (N odd) = 2D_N's terms, each with ,g if p = +1, ,u if p = -1"
            },
            {
                'N': 'even',
                'N_min': 2,
                'cases': [{'if': 'always', 'terms': ['E_{min(q, 2N-q)}']}],
                'family': 'Dnd',
                'generating_function': {
                    'denominator': ['2', '4N'],
                    'numerators': [{'if': '0 < k < N', 'irrep': 'E_{k}', 'numerator': 't^(2k) + t^(4N-2k)'}],
                    'parity': '+1',
                    'variable': 't^(2J)'
                },
                'q': 'm + N[p = -1] mod 2N',
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J,p) | 2D_Nd (N even) = sum_{m=1/2..J} E_{min(q,2N-q)}, q = m + N[p = -1] mod 2N'
            }
        ],
        'integer_J': 'rotation/O3#/subduction_rules',
        'parity': "the generating functions count the blocks at p = +1, as the members' records; at p = -1 the multiplicity of L is that of L (x) det, det the determinant character of the subgroup",
        'sections': "a section over C_N or S_2N (N odd) is restricted as its preimage, each spinor irrep renamed by the section's record (double/CONVENTIONS.md section 27)"
    },
    'subgroup_classes': {
        'aliases': [
            {'alias': '2C1h', 'class': '2C1v', 'symbol': '2C_s'},
            {'alias': '2D1', 'class': '2C2', 'symbol': '2C_2'},
            {'alias': '2D1d', 'class': '2C2h', 'symbol': '2C_2h'},
            {'alias': '2D1h', 'class': '2C2v', 'symbol': '2C_2v'}
        ],
        'continuous': [
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_infh'},
                'subgroup': {
                    'double_class': '2Cinf',
                    'order': {'reason': 'continuous-group', 'value': None},
                    'symbol': '2C_inf'
                }
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_infh'},
                'subgroup': {
                    'double_class': '2Cinfh',
                    'order': {'reason': 'continuous-group', 'value': None},
                    'symbol': '2C_infh'
                }
            },
            {
                'centralizer': {
                    'normalizer_index': {'reason': 'continuous-group', 'value': None},
                    'symbol': '2C_i'
                },
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_infh'},
                'subgroup': {
                    'double_class': '2Cinfv',
                    'order': {'reason': 'continuous-group', 'value': None},
                    'symbol': '2C_infv'
                }
            },
            {
                'centralizer': {
                    'normalizer_index': {'reason': 'continuous-group', 'value': None},
                    'symbol': '2C_i'
                },
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_infh'},
                'subgroup': {
                    'double_class': '2Dinf',
                    'order': {'reason': 'continuous-group', 'value': None},
                    'symbol': '2D_inf'
                }
            },
            {
                'centralizer': {
                    'normalizer_index': {'reason': 'continuous-group', 'value': None},
                    'symbol': '2C_i'
                },
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 1, 'symbol': '2D_infh'},
                'subgroup': {
                    'double_class': '2Dinfh',
                    'order': {'reason': 'continuous-group', 'value': None},
                    'symbol': '2D_infh'
                }
            },
            {
                'centralizer': {
                    'normalizer_index': {'reason': 'continuous-group', 'value': None},
                    'symbol': '2C_i'
                },
                'class_size': 1,
                'normal': True,
                'normalizer': {'index': 2, 'symbol': 'Pin^-(3)'},
                'subgroup': {
                    'double_class': 'SU2',
                    'order': {'reason': 'continuous-group', 'value': None},
                    'symbol': 'SU(2)'
                }
            }
        ],
        'count': {'continuous': 6, 'finite': 105},
        'finite': [
            {
                'centralizer': {'normalizer_index': 1, 'symbol': 'Pin^-(3)'},
                'class_size': 1,
                'normal': True,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': 'Pin^-(3)'},
                'subgroup': {'N': 1, 'double_class': '2C1', 'family': 'Cn', 'order': 2, 'symbol': '2C_1'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 2, 'double_class': '2C2', 'family': 'Cn', 'order': 4, 'symbol': '2C_2'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 3, 'double_class': '2C3', 'family': 'Cn', 'order': 6, 'symbol': '2C_3'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 4, 'double_class': '2C4', 'family': 'Cn', 'order': 8, 'symbol': '2C_4'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 5, 'double_class': '2C5', 'family': 'Cn', 'order': 10, 'symbol': '2C_5'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 6, 'double_class': '2C6', 'family': 'Cn', 'order': 12, 'symbol': '2C_6'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 7, 'double_class': '2C7', 'family': 'Cn', 'order': 14, 'symbol': '2C_7'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 8, 'double_class': '2C8', 'family': 'Cn', 'order': 16, 'symbol': '2C_8'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 9, 'double_class': '2C9', 'family': 'Cn', 'order': 18, 'symbol': '2C_9'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 10, 'double_class': '2C10', 'family': 'Cn', 'order': 20, 'symbol': '2C_10'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 11, 'double_class': '2C11', 'family': 'Cn', 'order': 22, 'symbol': '2C_11'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 12, 'double_class': '2C12', 'family': 'Cn', 'order': 24, 'symbol': '2C_12'}
            },
            {
                'centralizer': {'normalizer_index': 1, 'symbol': 'Pin^-(3)'},
                'class_size': 1,
                'normal': True,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': 'Pin^-(3)'},
                'subgroup': {'N': 1, 'double_class': 'C1', 'family': 'Cn', 'order': 1, 'symbol': 'C_1'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 3, 'double_class': 'C3', 'family': 'Cn', 'order': 3, 'symbol': 'C_3'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 5, 'double_class': 'C5', 'family': 'Cn', 'order': 5, 'symbol': 'C_5'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 7, 'double_class': 'C7', 'family': 'Cn', 'order': 7, 'symbol': 'C_7'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 9, 'double_class': 'C9', 'family': 'Cn', 'order': 9, 'symbol': 'C_9'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 11, 'double_class': 'C11', 'family': 'Cn', 'order': 11, 'symbol': 'C_11'}
            },
            {
                'centralizer': {'normalizer_index': 1, 'symbol': 'Pin^-(3)'},
                'class_size': 1,
                'normal': True,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': 'Pin^-(3)'},
                'subgroup': {'N': 1, 'double_class': '2S2', 'family': 'S2n', 'order': 4, 'symbol': '2C_i'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 2, 'double_class': '2S4', 'family': 'S2n', 'order': 8, 'symbol': '2S_4'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 3, 'double_class': '2S6', 'family': 'S2n', 'order': 12, 'symbol': '2S_6'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 4, 'double_class': '2S8', 'family': 'S2n', 'order': 16, 'symbol': '2S_8'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 5, 'double_class': '2S10', 'family': 'S2n', 'order': 20, 'symbol': '2S_10'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 6, 'double_class': '2S12', 'family': 'S2n', 'order': 24, 'symbol': '2S_12'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 7, 'double_class': '2S14', 'family': 'S2n', 'order': 28, 'symbol': '2S_14'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 8, 'double_class': '2S16', 'family': 'S2n', 'order': 32, 'symbol': '2S_16'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 9, 'double_class': '2S18', 'family': 'S2n', 'order': 36, 'symbol': '2S_18'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 10, 'double_class': '2S20', 'family': 'S2n', 'order': 40, 'symbol': '2S_20'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 11, 'double_class': '2S22', 'family': 'S2n', 'order': 44, 'symbol': '2S_22'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 12, 'double_class': '2S24', 'family': 'S2n', 'order': 48, 'symbol': '2S_24'}
            },
            {
                'centralizer': {'normalizer_index': 1, 'symbol': 'Pin^-(3)'},
                'class_size': 1,
                'normal': True,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': 'Pin^-(3)'},
                'subgroup': {'N': 1, 'double_class': 'S2', 'family': 'S2n', 'order': 2, 'symbol': 'C_i'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 3, 'double_class': 'S6', 'family': 'S2n', 'order': 6, 'symbol': 'S_6'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 5, 'double_class': 'S10', 'family': 'S2n', 'order': 10, 'symbol': 'S_10'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 7, 'double_class': 'S14', 'family': 'S2n', 'order': 14, 'symbol': 'S_14'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 9, 'double_class': 'S18', 'family': 'S2n', 'order': 18, 'symbol': 'S_18'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 11, 'double_class': 'S22', 'family': 'S2n', 'order': 22, 'symbol': 'S_22'}
            },
            {
                'centralizer': {'normalizer_index': 1, 'symbol': 'Pin^-(3)'},
                'class_size': 1,
                'normal': True,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': 'Pin^-(3)'},
                'subgroup': {'N': 1, 'double_class': 'S2b', 'family': 'S2n', 'order': 2, 'symbol': 'C_ib'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 3, 'double_class': 'S6b', 'family': 'S2n', 'order': 6, 'symbol': 'S_6b'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 5, 'double_class': 'S10b', 'family': 'S2n', 'order': 10, 'symbol': 'S_10b'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 7, 'double_class': 'S14b', 'family': 'S2n', 'order': 14, 'symbol': 'S_14b'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 9, 'double_class': 'S18b', 'family': 'S2n', 'order': 18, 'symbol': 'S_18b'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 11, 'double_class': 'S22b', 'family': 'S2n', 'order': 22, 'symbol': 'S_22b'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 2, 'double_class': '2C2h', 'family': 'Cnh', 'order': 8, 'symbol': '2C_2h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 3, 'double_class': '2C3h', 'family': 'Cnh', 'order': 12, 'symbol': '2C_3h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 4, 'double_class': '2C4h', 'family': 'Cnh', 'order': 16, 'symbol': '2C_4h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 5, 'double_class': '2C5h', 'family': 'Cnh', 'order': 20, 'symbol': '2C_5h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 6, 'double_class': '2C6h', 'family': 'Cnh', 'order': 24, 'symbol': '2C_6h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 7, 'double_class': '2C7h', 'family': 'Cnh', 'order': 28, 'symbol': '2C_7h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 8, 'double_class': '2C8h', 'family': 'Cnh', 'order': 32, 'symbol': '2C_8h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 9, 'double_class': '2C9h', 'family': 'Cnh', 'order': 36, 'symbol': '2C_9h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 10, 'double_class': '2C10h', 'family': 'Cnh', 'order': 40, 'symbol': '2C_10h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 11, 'double_class': '2C11h', 'family': 'Cnh', 'order': 44, 'symbol': '2C_11h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 12, 'double_class': '2C12h', 'family': 'Cnh', 'order': 48, 'symbol': '2C_12h'}
            },
            {
                'centralizer': {'normalizer_index': 2, 'symbol': '2C_infh'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_infh'},
                'subgroup': {'N': 1, 'double_class': '2C1v', 'family': 'Cnv', 'order': 4, 'symbol': '2C_s'}
            },
            {
                'centralizer': {'normalizer_index': 8, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_4h'},
                'subgroup': {'N': 2, 'double_class': '2C2v', 'family': 'Cnv', 'order': 8, 'symbol': '2C_2v'}
            },
            {
                'centralizer': {'normalizer_index': 12, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_6h'},
                'subgroup': {'N': 3, 'double_class': '2C3v', 'family': 'Cnv', 'order': 12, 'symbol': '2C_3v'}
            },
            {
                'centralizer': {'normalizer_index': 16, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_8h'},
                'subgroup': {'N': 4, 'double_class': '2C4v', 'family': 'Cnv', 'order': 16, 'symbol': '2C_4v'}
            },
            {
                'centralizer': {'normalizer_index': 20, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_10h'},
                'subgroup': {'N': 5, 'double_class': '2C5v', 'family': 'Cnv', 'order': 20, 'symbol': '2C_5v'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_12h'},
                'subgroup': {'N': 6, 'double_class': '2C6v', 'family': 'Cnv', 'order': 24, 'symbol': '2C_6v'}
            },
            {
                'centralizer': {'normalizer_index': 28, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_14h'},
                'subgroup': {'N': 7, 'double_class': '2C7v', 'family': 'Cnv', 'order': 28, 'symbol': '2C_7v'}
            },
            {
                'centralizer': {'normalizer_index': 32, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_16h'},
                'subgroup': {'N': 8, 'double_class': '2C8v', 'family': 'Cnv', 'order': 32, 'symbol': '2C_8v'}
            },
            {
                'centralizer': {'normalizer_index': 36, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_18h'},
                'subgroup': {'N': 9, 'double_class': '2C9v', 'family': 'Cnv', 'order': 36, 'symbol': '2C_9v'}
            },
            {
                'centralizer': {'normalizer_index': 40, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_20h'},
                'subgroup': {'N': 10, 'double_class': '2C10v', 'family': 'Cnv', 'order': 40, 'symbol': '2C_10v'}
            },
            {
                'centralizer': {'normalizer_index': 44, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_22h'},
                'subgroup': {'N': 11, 'double_class': '2C11v', 'family': 'Cnv', 'order': 44, 'symbol': '2C_11v'}
            },
            {
                'centralizer': {'normalizer_index': 48, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_24h'},
                'subgroup': {'N': 12, 'double_class': '2C12v', 'family': 'Cnv', 'order': 48, 'symbol': '2C_12v'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 12, 'symbol': '2O_h'},
                'subgroup': {'N': 2, 'double_class': '2D2', 'family': 'Dn', 'order': 8, 'symbol': '2D_2'}
            },
            {
                'centralizer': {'normalizer_index': 12, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_6h'},
                'subgroup': {'N': 3, 'double_class': '2D3', 'family': 'Dn', 'order': 12, 'symbol': '2D_3'}
            },
            {
                'centralizer': {'normalizer_index': 16, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_8h'},
                'subgroup': {'N': 4, 'double_class': '2D4', 'family': 'Dn', 'order': 16, 'symbol': '2D_4'}
            },
            {
                'centralizer': {'normalizer_index': 20, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_10h'},
                'subgroup': {'N': 5, 'double_class': '2D5', 'family': 'Dn', 'order': 20, 'symbol': '2D_5'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_12h'},
                'subgroup': {'N': 6, 'double_class': '2D6', 'family': 'Dn', 'order': 24, 'symbol': '2D_6'}
            },
            {
                'centralizer': {'normalizer_index': 28, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_14h'},
                'subgroup': {'N': 7, 'double_class': '2D7', 'family': 'Dn', 'order': 28, 'symbol': '2D_7'}
            },
            {
                'centralizer': {'normalizer_index': 32, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_16h'},
                'subgroup': {'N': 8, 'double_class': '2D8', 'family': 'Dn', 'order': 32, 'symbol': '2D_8'}
            },
            {
                'centralizer': {'normalizer_index': 36, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_18h'},
                'subgroup': {'N': 9, 'double_class': '2D9', 'family': 'Dn', 'order': 36, 'symbol': '2D_9'}
            },
            {
                'centralizer': {'normalizer_index': 40, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_20h'},
                'subgroup': {'N': 10, 'double_class': '2D10', 'family': 'Dn', 'order': 40, 'symbol': '2D_10'}
            },
            {
                'centralizer': {'normalizer_index': 44, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_22h'},
                'subgroup': {'N': 11, 'double_class': '2D11', 'family': 'Dn', 'order': 44, 'symbol': '2D_11'}
            },
            {
                'centralizer': {'normalizer_index': 48, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2D_24h'},
                'subgroup': {'N': 12, 'double_class': '2D12', 'family': 'Dn', 'order': 48, 'symbol': '2D_12'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 6, 'symbol': '2O_h'},
                'subgroup': {'N': 2, 'double_class': '2D2h', 'family': 'Dnh', 'order': 16, 'symbol': '2D_2h'}
            },
            {
                'centralizer': {'normalizer_index': 12, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_6h'},
                'subgroup': {'N': 3, 'double_class': '2D3h', 'family': 'Dnh', 'order': 24, 'symbol': '2D_3h'}
            },
            {
                'centralizer': {'normalizer_index': 16, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_8h'},
                'subgroup': {'N': 4, 'double_class': '2D4h', 'family': 'Dnh', 'order': 32, 'symbol': '2D_4h'}
            },
            {
                'centralizer': {'normalizer_index': 20, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_10h'},
                'subgroup': {'N': 5, 'double_class': '2D5h', 'family': 'Dnh', 'order': 40, 'symbol': '2D_5h'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_12h'},
                'subgroup': {'N': 6, 'double_class': '2D6h', 'family': 'Dnh', 'order': 48, 'symbol': '2D_6h'}
            },
            {
                'centralizer': {'normalizer_index': 28, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_14h'},
                'subgroup': {'N': 7, 'double_class': '2D7h', 'family': 'Dnh', 'order': 56, 'symbol': '2D_7h'}
            },
            {
                'centralizer': {'normalizer_index': 32, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_16h'},
                'subgroup': {'N': 8, 'double_class': '2D8h', 'family': 'Dnh', 'order': 64, 'symbol': '2D_8h'}
            },
            {
                'centralizer': {'normalizer_index': 36, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_18h'},
                'subgroup': {'N': 9, 'double_class': '2D9h', 'family': 'Dnh', 'order': 72, 'symbol': '2D_9h'}
            },
            {
                'centralizer': {'normalizer_index': 40, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_20h'},
                'subgroup': {'N': 10, 'double_class': '2D10h', 'family': 'Dnh', 'order': 80, 'symbol': '2D_10h'}
            },
            {
                'centralizer': {'normalizer_index': 44, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_22h'},
                'subgroup': {'N': 11, 'double_class': '2D11h', 'family': 'Dnh', 'order': 88, 'symbol': '2D_11h'}
            },
            {
                'centralizer': {'normalizer_index': 48, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_24h'},
                'subgroup': {'N': 12, 'double_class': '2D12h', 'family': 'Dnh', 'order': 96, 'symbol': '2D_12h'}
            },
            {
                'centralizer': {'normalizer_index': 8, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_4h'},
                'subgroup': {'N': 2, 'double_class': '2D2d', 'family': 'Dnd', 'order': 16, 'symbol': '2D_2d'}
            },
            {
                'centralizer': {'normalizer_index': 12, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_6h'},
                'subgroup': {'N': 3, 'double_class': '2D3d', 'family': 'Dnd', 'order': 24, 'symbol': '2D_3d'}
            },
            {
                'centralizer': {'normalizer_index': 16, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_8h'},
                'subgroup': {'N': 4, 'double_class': '2D4d', 'family': 'Dnd', 'order': 32, 'symbol': '2D_4d'}
            },
            {
                'centralizer': {'normalizer_index': 20, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_10h'},
                'subgroup': {'N': 5, 'double_class': '2D5d', 'family': 'Dnd', 'order': 40, 'symbol': '2D_5d'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_12h'},
                'subgroup': {'N': 6, 'double_class': '2D6d', 'family': 'Dnd', 'order': 48, 'symbol': '2D_6d'}
            },
            {
                'centralizer': {'normalizer_index': 28, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_14h'},
                'subgroup': {'N': 7, 'double_class': '2D7d', 'family': 'Dnd', 'order': 56, 'symbol': '2D_7d'}
            },
            {
                'centralizer': {'normalizer_index': 32, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_16h'},
                'subgroup': {'N': 8, 'double_class': '2D8d', 'family': 'Dnd', 'order': 64, 'symbol': '2D_8d'}
            },
            {
                'centralizer': {'normalizer_index': 36, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_18h'},
                'subgroup': {'N': 9, 'double_class': '2D9d', 'family': 'Dnd', 'order': 72, 'symbol': '2D_9d'}
            },
            {
                'centralizer': {'normalizer_index': 40, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_20h'},
                'subgroup': {'N': 10, 'double_class': '2D10d', 'family': 'Dnd', 'order': 80, 'symbol': '2D_10d'}
            },
            {
                'centralizer': {'normalizer_index': 44, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_22h'},
                'subgroup': {'N': 11, 'double_class': '2D11d', 'family': 'Dnd', 'order': 88, 'symbol': '2D_11d'}
            },
            {
                'centralizer': {'normalizer_index': 48, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2D_24h'},
                'subgroup': {'N': 12, 'double_class': '2D12d', 'family': 'Dnd', 'order': 96, 'symbol': '2D_12d'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 4, 'symbol': '2O_h'},
                'subgroup': {'double_class': '2T', 'order': 24, 'symbol': '2T'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2O_h'},
                'subgroup': {'double_class': '2Th', 'order': 48, 'symbol': '2T_h'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2O_h'},
                'subgroup': {'double_class': '2Td', 'order': 48, 'symbol': '2T_d'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2O_h'},
                'subgroup': {'double_class': '2O', 'order': 48, 'symbol': '2O'}
            },
            {
                'centralizer': {'normalizer_index': 24, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 1, 'symbol': '2O_h'},
                'subgroup': {'double_class': '2Oh', 'order': 96, 'symbol': '2O_h'}
            },
            {
                'centralizer': {'normalizer_index': 60, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 2, 'symbol': '2I_h'},
                'subgroup': {'double_class': '2I', 'order': 120, 'symbol': '2I'}
            },
            {
                'centralizer': {'normalizer_index': 60, 'symbol': '2C_i'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'index': 1, 'symbol': '2I_h'},
                'subgroup': {'double_class': '2Ih', 'order': 240, 'symbol': '2I_h'}
            }
        ]
    },
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 2, '2,2': 3, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 2, '2,1': 2, '2,2': 3, '3,1': 2},
                    'vectors': ['axial', 'axial']
                }
            ],
            'index': '1/2',
            'level': 'Dhalfg',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1]},
                'polar': {'denominator': [2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 5, '2,1': 0, '2,2': 7, '3,1': 5},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 7, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 5, '2,1': 4, '2,2': 7, '3,1': 5},
                    'vectors': ['axial', 'axial']
                }
            ],
            'index': '3/2',
            'level': 'Dhalfg',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1, 0, 1]},
                'polar': {'denominator': [2], 'numerator': [1, 0, 1]}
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
            'index': '5/2',
            'level': 'Dhalfg',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1]},
                'polar': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]}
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
            'index': '7/2',
            'level': 'Dhalfg',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'polar': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 0, '1,3': 2, '2,1': 0, '2,2': 3, '3,1': 2},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 2, '2,2': 3, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 2, '2,1': 2, '2,2': 3, '3,1': 2},
                    'vectors': ['axial', 'axial']
                }
            ],
            'index': '1/2',
            'level': 'Dhalfu',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1]},
                'polar': {'denominator': [2], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 0, '1,3': 5, '2,1': 0, '2,2': 7, '3,1': 5},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 0, '1,2': 0, '1,3': 0, '2,1': 4, '2,2': 7, '3,1': 0},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 5, '2,1': 4, '2,2': 7, '3,1': 5},
                    'vectors': ['axial', 'axial']
                }
            ],
            'index': '3/2',
            'level': 'Dhalfu',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1, 0, 1]},
                'polar': {'denominator': [2], 'numerator': [1, 0, 1]}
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
            'index': '5/2',
            'level': 'Dhalfu',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1]},
                'polar': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1]}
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
            'index': '7/2',
            'level': 'Dhalfu',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'polar': {'denominator': [2], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
            }
        }
    ]
}
