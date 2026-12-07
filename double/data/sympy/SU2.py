# SU2 (SU(2)): data/json/SU2.json as a Python dict of SymPy values.
# Matrices act on row vectors and a product applies its left factor first (CONVENTIONS.md, section 4.3, for column vectors).
from sympy import I, Rational, S, exp, pi, sqrt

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
                    'haar_mass': [1, 1],
                    'id': 'Cphi',
                    'kind': 'arc',
                    'label': 'C~(omega)',
                    'matrix': [['exp(-i x)', '0'], ['0', 'exp(+i x)']],
                    'measure': {
                        'density_dt': {
                            'f': 'trig',
                            'terms': [
                                {
                                    'cos': Rational(1,1),
                                    'harmonic': {'coefficient': 0, 'constant': 0},
                                    'sin': Rational(0,1)
                                },
                                {
                                    'cos': Rational(-1,1),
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
        'family_count': 1,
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
                    }
                },
                'conjugate_of': None,
                'degeneracy': 'one irrep of dimension 2j+1 for every half-odd j >= 1/2',
                'dim': {'coefficient': 2, 'constant': 1, 'index_symbol': 'j'},
                'frobenius_schur': -1,
                'id': 'Dhalf',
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(2,1), 'bE': Rational(-2,1)},
                        'id': 'D1h',
                        'index': Rational(1,2),
                        'label': 'D^(1/2)'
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(4,1), 'bE': Rational(-4,1)},
                        'id': 'D3h',
                        'index': Rational(3,2),
                        'label': 'D^(3/2)'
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(6,1), 'bE': Rational(-6,1)},
                        'id': 'D5h',
                        'index': Rational(5,2),
                        'label': 'D^(5/2)'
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(8,1), 'bE': Rational(-8,1)},
                        'id': 'D7h',
                        'index': Rational(7,2),
                        'label': 'D^(7/2)'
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(10,1), 'bE': Rational(-10,1)},
                        'id': 'D9h',
                        'index': Rational(9,2),
                        'label': 'D^(9/2)'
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(12,1), 'bE': Rational(-12,1)},
                        'id': 'D11h',
                        'index': Rational(11,2),
                        'label': 'D^(11/2)'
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(14,1), 'bE': Rational(-14,1)},
                        'id': 'D13h',
                        'index': Rational(13,2),
                        'label': 'D^(13/2)'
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(16,1), 'bE': Rational(-16,1)},
                        'id': 'D15h',
                        'index': Rational(15,2),
                        'label': 'D^(15/2)'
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(18,1), 'bE': Rational(-18,1)},
                        'id': 'D17h',
                        'index': Rational(17,2),
                        'label': 'D^(17/2)'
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
                            }
                        },
                        'chi_at_atoms': {},
                        'chi_at_points': {'C2': Rational(0,1), 'E': Rational(20,1), 'bE': Rational(-20,1)},
                        'id': 'D19h',
                        'index': Rational(19,2),
                        'label': 'D^(19/2)'
                    }
                ],
                'kernel': 'C_1',
                'label_template': 'D^(j)',
                'matrices': {
                    'basis': 'spherical: the kets |j,m> of D^(j,+1) (double/CONVENTIONS.md section 26.1), m = j, j-1, ..., -j; partner mu = j - m + 1',
                    'dim': '2j+1',
                    'entries': {
                        'Cphi': {
                            'det': 1,
                            'diag': 'exp(2i m x), m = j, ..., -j',
                            'form': 'diagonal',
                            'trace': 'sum_{m=-j}^{j} cos(2m x)'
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
                'mulliken': 'D^(j)'
            }
        ],
        'materialised_index_range': [Rational(1,2), Rational(19,2)],
        'vector_families': 'rotation/SO3#/character_functions/irrep_families'
    },
    'clebsch_gordan': {
        'files': [
            {'path': 'data/clebsch_gordan/SU2/00.json', 'products': 10, 'twoj1': 0},
            {'path': 'data/clebsch_gordan/SU2/01.json', 'products': 20, 'twoj1': 1},
            {'path': 'data/clebsch_gordan/SU2/02.json', 'products': 9, 'twoj1': 2},
            {'path': 'data/clebsch_gordan/SU2/03.json', 'products': 18, 'twoj1': 3},
            {'path': 'data/clebsch_gordan/SU2/04.json', 'products': 8, 'twoj1': 4},
            {'path': 'data/clebsch_gordan/SU2/05.json', 'products': 16, 'twoj1': 5},
            {'path': 'data/clebsch_gordan/SU2/06.json', 'products': 7, 'twoj1': 6},
            {'path': 'data/clebsch_gordan/SU2/07.json', 'products': 14, 'twoj1': 7},
            {'path': 'data/clebsch_gordan/SU2/08.json', 'products': 6, 'twoj1': 8},
            {'path': 'data/clebsch_gordan/SU2/09.json', 'products': 12, 'twoj1': 9},
            {'path': 'data/clebsch_gordan/SU2/10.json', 'products': 5, 'twoj1': 10},
            {'path': 'data/clebsch_gordan/SU2/11.json', 'products': 10, 'twoj1': 11},
            {'path': 'data/clebsch_gordan/SU2/12.json', 'products': 4, 'twoj1': 12},
            {'path': 'data/clebsch_gordan/SU2/13.json', 'products': 8, 'twoj1': 13},
            {'path': 'data/clebsch_gordan/SU2/14.json', 'products': 3, 'twoj1': 14},
            {'path': 'data/clebsch_gordan/SU2/15.json', 'products': 6, 'twoj1': 15},
            {'path': 'data/clebsch_gordan/SU2/16.json', 'products': 2, 'twoj1': 16},
            {'path': 'data/clebsch_gordan/SU2/17.json', 'products': 4, 'twoj1': 17},
            {'path': 'data/clebsch_gordan/SU2/18.json', 'products': 1, 'twoj1': 18},
            {'path': 'data/clebsch_gordan/SU2/19.json', 'products': 2, 'twoj1': 19}
        ],
        'group': 'SU(2)',
        'kind': 'table-files',
        'rules': [
            'D^(j1) (x) D^(j2) = sum_{J=|j1-j2|}^{j1+j2} D^(J), each J once: SU(2) is simply reducible',
            '<j1 m1 j2 m2 | J M> in the Condon-Shortley convention (Varshalovich, Moskalev and Khersonskii 1988, 8.1.1): real, zero unless M = m1 + m2, and <j1 j1 j2 J-j1 | J J> > 0',
            'C[(i,k), mu] = <j1 m1 j2 m2 | J M> with i = j1 - m1 + 1, k = j2 - m2 + 1, mu = J - M + 1 (m descending), on the kets |j,m> of D^(j,+1) (double/CONVENTIONS.md section 26.1)',
            'closed form (van der Waerden, Racah; VMK 8.2.1 eq. 3), at integer and half-integer j: <j1 m1 j2 m2 | J M> = delta_{M,m1+m2} sqrt((2J+1) (j1+j2-J)! (j1-j2+J)! (-j1+j2+J)! / (j1+j2+J+1)!) sqrt((j1+m1)! (j1-m1)! (j2+m2)! (j2-m2)! (J+M)! (J-M)!) sum_z (-1)^z / (z! (j1+j2-J-z)! (j1-m1-z)! (j2+m2-z)! (J-j2+m1+z)! (J-j1-m2+z)!), over the z for which every factorial argument is >= 0',
            'symmetries (VMK 8.4): <j1 m1 j2 m2|J M> = (-1)^{j1+j2-J} <j2 m2 j1 m1|J M> = (-1)^{j1+j2-J} <j1 -m1 j2 -m2|J -M>',
            "the products j1 <= j2 <= 10 with j1 or j2 half-integer are in one file per 2j1, data/clebsch_gordan/SU2/<NN>.json with NN = 2j1 in two digits (00 to 19); the products of two integer j are SO3's (vector_products)"
        ],
        'twoJ_max_tabulated': 20,
        'vector_products': 'rotation/SO3#/clebsch_gordan/products'
    },
    'domain': 'continuous',
    'fundamental_domain': {
        'harmonics': 'rotation/SO3#/fundamental_domain/harmonics',
        'image': 'rotation/SO3#/fundamental_domain',
        'space': {'lens': {'reason': 'not-defined-for-family', 'value': None}, 'name': 'point'},
        'volumes': {
            'domain': {'coefficient': [2, 1], 'dimension': 0, 'pi_power': 0},
            'group': {'coefficient': [16, 1], 'dimension': 3, 'pi_power': 2},
            'pin_minus_3': {'coefficient': [32, 1], 'dimension': 3, 'pi_power': 2}
        }
    },
    'fusion': {
        'condition_grammar': ['always'],
        'families': ['D', 'Dhalf'],
        'family_labels': {'D': 'D^(J)', 'Dhalf': 'D^(j)'},
        'identity': {'family': 'D', 'index': 0},
        'index_grammar': ['J1', 'j1', 'j2', 'J', 'j', 'K', '|J1-j2|', 'J1+j2', '|j1-j2|', 'j1+j2', '0', '1', '2j', '2j-1'],
        'index_symbols': {'a': 'J1 or j1', 'b': 'j2', 'square': 'j'},
        'kind': 'family-law',
        'rules': [
            {
                'a': {'family': 'D', 'index': 'J1'},
                'b': {'family': 'Dhalf', 'index': 'j2'},
                'condition': 'always',
                'display': 'D^(J1) (x) D^(j2) = sum_{j=|J1-j2|}^{J1+j2} D^(j)',
                'terms': [
                    {
                        'family': 'Dhalf',
                        'index_range': {'from': '|J1-j2|', 'step': 1, 'symbol': 'j', 'to': 'J1+j2'},
                        'mult': 1
                    }
                ]
            },
            {
                'a': {'family': 'Dhalf', 'index': 'j1'},
                'b': {'family': 'Dhalf', 'index': 'j2'},
                'condition': 'always',
                'display': 'D^(j1) (x) D^(j2) = sum_{J=|j1-j2|}^{j1+j2} D^(J)',
                'terms': [
                    {
                        'family': 'D',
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
                        'family': 'D',
                        'index_range': {'from': '0', 'step': 2, 'symbol': 'K', 'to': '2j-1'},
                        'mult': 1
                    }
                ],
                'display': 'D^(j) (x) D^(j) = sum_{K=1}^{2j, step 2} D^(K) + {sum_{K=0}^{2j-1, step 2} D^(K)}',
                'family': 'Dhalf',
                'index': 'j',
                'symmetric': [
                    {
                        'family': 'D',
                        'index_range': {'from': '1', 'step': 2, 'symbol': 'K', 'to': '2j'},
                        'mult': 1
                    }
                ]
            }
        ],
        'vector_rules': 'rotation/SO3#/fusion'
    },
    'group': {
        'abstract_type': 'SU(2)',
        'alternative_names': [{'source': None, 'symbol': '2K'}, {'source': None, 'symbol': 'Spin(3)'}],
        'altmann_T': {'reason': 'not-in-source', 'value': None},
        'center': {
            'double_class': '2C1',
            'index': {'reason': 'continuous-group', 'value': None},
            'order': 2,
            'symbol': '2C_1'
        },
        'centralizer': {
            'normalizer_index': {'reason': 'continuous-group', 'value': None},
            'symbol': '2C_i'
        },
        'commutator_subgroup': {
            'double_class': 'SU2',
            'index': 1,
            'order': {'reason': 'continuous-group', 'value': None},
            'symbol': 'SU(2)'
        },
        'conway_smith': {'reason': 'not-in-source', 'value': None},
        'cover_of': 'rotation/SO3#',
        'gap_smallgroup_id': {'reason': 'continuous-group', 'value': None},
        'hermann_mauguin': '^dinfinf',
        'hk': {'reason': 'not-defined-for-family', 'value': None},
        'normalizer': {'index': 2, 'symbol': 'Pin^-(3)'},
        'order': {'reason': 'continuous-group', 'value': None},
        'product_form': {
            'count': {'direct': 0, 'semidirect': 0},
            'decomposable': False,
            'direct': [],
            'semidirect': [],
            'su2_subgroup': {'double_class': 'SU2', 'improper_complements': [], 'index': 1, 'symbol': 'SU(2)'}
        },
        'su2_subgroup': 'SU(2)',
        'symbol': 'SU(2)',
        'symmetry_number': 'rotation/SO3#/group/symmetry_number'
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
                    'irrep': 'D^(1/2)',
                    'irrep_id': 'D1h',
                    'twoJ': 1
                },
                {
                    'dim': 4,
                    'hilbert_series': {'denominator': [4], 'numerator': [1]},
                    'irrep': 'D^(3/2)',
                    'irrep_id': 'D3h',
                    'twoJ': 3
                },
                {
                    'dim': 6,
                    'hilbert_series': {
                        'denominator': [4, 8, 12],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'D^(5/2)',
                    'irrep_id': 'D5h',
                    'twoJ': 5
                },
                {
                    'dim': 8,
                    'hilbert_series': {
                        'denominator': [4, 8, 8, 12, 30],
                        'numerator': [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 5, 0, 4, 0, 3, 0, 9, 0, 4, 0, 5, 0, 8, 0, 4, 0, 4, 0, 8, 0, 5, 0, 4, 0, 9, 0, 3, 0, 4, 0, 5, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
                    },
                    'irrep': 'D^(7/2)',
                    'irrep_id': 'D7h',
                    'twoJ': 7
                }
            ],
            'levels': [],
            'twoJ_max': 7
        },
        'vector_pairs': 'rotation/SO3#/invariants/vector_pairs'
    },
    'jj_configurations': {
        'levels': [
            {
                'dim': 2,
                'kind': 'pseudoreal',
                'members': ['D^(1/2)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(1/2)', 'multiplicity': 1}]},
                    {'n': 2, 'terms': [{'irrep': 'D^(0)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 4,
                'kind': 'pseudoreal',
                'members': ['D^(3/2)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(3/2)', 'multiplicity': 1}]},
                    {
                        'n': 2,
                        'terms': [{'irrep': 'D^(0)', 'multiplicity': 1}, {'irrep': 'D^(2)', 'multiplicity': 1}]
                    },
                    {'n': 3, 'terms': [{'irrep': 'D^(3/2)', 'multiplicity': 1}]},
                    {'n': 4, 'terms': [{'irrep': 'D^(0)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 6,
                'kind': 'pseudoreal',
                'members': ['D^(5/2)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(5/2)', 'multiplicity': 1}]},
                    {
                        'n': 2,
                        'terms': [
                            {'irrep': 'D^(0)', 'multiplicity': 1},
                            {'irrep': 'D^(2)', 'multiplicity': 1},
                            {'irrep': 'D^(4)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 3,
                        'terms': [
                            {'irrep': 'D^(3/2)', 'multiplicity': 1},
                            {'irrep': 'D^(5/2)', 'multiplicity': 1},
                            {'irrep': 'D^(9/2)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 4,
                        'terms': [
                            {'irrep': 'D^(0)', 'multiplicity': 1},
                            {'irrep': 'D^(2)', 'multiplicity': 1},
                            {'irrep': 'D^(4)', 'multiplicity': 1}
                        ]
                    },
                    {'n': 5, 'terms': [{'irrep': 'D^(5/2)', 'multiplicity': 1}]},
                    {'n': 6, 'terms': [{'irrep': 'D^(0)', 'multiplicity': 1}]}
                ]
            },
            {
                'dim': 8,
                'kind': 'pseudoreal',
                'members': ['D^(7/2)'],
                'powers': [
                    {'n': 0, 'terms': [{'irrep': 'D^(0)', 'multiplicity': 1}]},
                    {'n': 1, 'terms': [{'irrep': 'D^(7/2)', 'multiplicity': 1}]},
                    {
                        'n': 2,
                        'terms': [
                            {'irrep': 'D^(0)', 'multiplicity': 1},
                            {'irrep': 'D^(2)', 'multiplicity': 1},
                            {'irrep': 'D^(4)', 'multiplicity': 1},
                            {'irrep': 'D^(6)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 3,
                        'terms': [
                            {'irrep': 'D^(3/2)', 'multiplicity': 1},
                            {'irrep': 'D^(5/2)', 'multiplicity': 1},
                            {'irrep': 'D^(7/2)', 'multiplicity': 1},
                            {'irrep': 'D^(9/2)', 'multiplicity': 1},
                            {'irrep': 'D^(11/2)', 'multiplicity': 1},
                            {'irrep': 'D^(15/2)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 4,
                        'terms': [
                            {'irrep': 'D^(0)', 'multiplicity': 1},
                            {'irrep': 'D^(2)', 'multiplicity': 2},
                            {'irrep': 'D^(4)', 'multiplicity': 2},
                            {'irrep': 'D^(5)', 'multiplicity': 1},
                            {'irrep': 'D^(6)', 'multiplicity': 1},
                            {'irrep': 'D^(8)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 5,
                        'terms': [
                            {'irrep': 'D^(3/2)', 'multiplicity': 1},
                            {'irrep': 'D^(5/2)', 'multiplicity': 1},
                            {'irrep': 'D^(7/2)', 'multiplicity': 1},
                            {'irrep': 'D^(9/2)', 'multiplicity': 1},
                            {'irrep': 'D^(11/2)', 'multiplicity': 1},
                            {'irrep': 'D^(15/2)', 'multiplicity': 1}
                        ]
                    },
                    {
                        'n': 6,
                        'terms': [
                            {'irrep': 'D^(0)', 'multiplicity': 1},
                            {'irrep': 'D^(2)', 'multiplicity': 1},
                            {'irrep': 'D^(4)', 'multiplicity': 1},
                            {'irrep': 'D^(6)', 'multiplicity': 1}
                        ]
                    },
                    {'n': 7, 'terms': [{'irrep': 'D^(7/2)', 'multiplicity': 1}]},
                    {'n': 8, 'terms': [{'irrep': 'D^(0)', 'multiplicity': 1}]}
                ]
            }
        ],
        'rule': 'Lambda^n of the spinor level L, n = 0, ..., dim L: chi = e_n(g), n e_n = sum_{k=1}^{n} (-1)^(k-1) e_(n-k) chi_L(g^k); Lambda^(d-n)(L) = Lambda^n(L) (x) Lambda^d(L)'
    },
    'level_couplings': {
        'condition_grammar': ['always', 'K even', 'K odd', 'K <= 2j', 'K > 2j'],
        'families': [
            {
                'family': 'Dhalf',
                'from': '1/2',
                'index': 'j',
                'rules': {
                    'axial': [{'condition': 'K <= 2j', 'count': 1}, {'condition': 'K > 2j', 'count': 0}],
                    'polar': [{'condition': 'K <= 2j', 'count': 1}, {'condition': 'K > 2j', 'count': 0}]
                }
            }
        ],
        'file': 'data/level_couplings/SU2.json.gz',
        'levels': [
            {
                'alias': 'J = 1/2',
                'dimension': 2,
                'index': '1/2',
                'level': 'Dhalf',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'D', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'dipolar': 3,
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'octupolar': 0,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1], 'polar': [1]}
                },
                'rows': {'axial': {'count': [1, 1, 0, 0, 0]}, 'polar': {'count': [1, 1, 0, 0, 0]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [1, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 1]}
                }
            },
            {
                'alias': 'J = 3/2',
                'dimension': 4,
                'index': '3/2',
                'level': 'Dhalf',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'D', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1, 2], 'polar': [1, 2]}
                },
                'rows': {'axial': {'count': [1, 1, 1, 1, 0]}, 'polar': {'count': [1, 1, 1, 1, 0]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [1, 1, 1, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 1, 1, 1]}
                }
            },
            {
                'alias': 'J = 5/2',
                'dimension': 6,
                'index': '5/2',
                'level': 'Dhalf',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'D', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1, 2], 'polar': [1, 2]}
                },
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1]}
                }
            },
            {
                'alias': 'J = 7/2',
                'dimension': 8,
                'index': '7/2',
                'level': 'Dhalf',
                'operators': {
                    'terms': [
                        {'index': '0', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '1', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '2', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '3', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '4', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '5', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '6', 'irrep': 'D', 'multiplicity': 1},
                        {'index': '7', 'irrep': 'D', 'multiplicity': 1}
                    ]
                },
                'properties': {
                    'first_rank_splitting': 1,
                    'g_matrix_rank': 3,
                    'operator_span': 3,
                    'splits_first_order': {'axial': [1, 2], 'polar': [1, 2]}
                },
                'rows': {'axial': {'count': [1, 1, 1, 1, 1]}, 'polar': {'count': [1, 1, 1, 1, 1]}},
                'series': {
                    'axial': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1]},
                    'polar': {'denominator': [], 'numerator': [1, 1, 1, 1, 1, 1, 1, 1]}
                }
            }
        ],
        'symbols': {'index': 'j', 'rank': 'K'}
    },
    'orbit_space': 'rotation/SO3#/orbit_space',
    'schema': 'point-group-atlas/double/group-continuous/1',
    'spin_orbit_levels': {
        'levels': [
            {
                'orbital': 'D^(0)',
                'terms': [{'irrep': 'D^(1/2)', 'irrep_id': 'D1h', 'multiplicity': 1}],
                'twoS': 1
            },
            {'orbital': 'D^(0)', 'terms': [{'irrep': 'D^(1)', 'multiplicity': 1}], 'twoS': 2},
            {
                'orbital': 'D^(0)',
                'terms': [{'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1}],
                'twoS': 3
            },
            {'orbital': 'D^(0)', 'terms': [{'irrep': 'D^(2)', 'multiplicity': 1}], 'twoS': 4},
            {
                'orbital': 'D^(0)',
                'terms': [{'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1}],
                'twoS': 5
            },
            {'orbital': 'D^(0)', 'terms': [{'irrep': 'D^(3)', 'multiplicity': 1}], 'twoS': 6},
            {
                'orbital': 'D^(0)',
                'terms': [{'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1}],
                'twoS': 7
            },
            {
                'orbital': 'D^(1)',
                'terms': [
                    {'irrep': 'D^(1/2)', 'irrep_id': 'D1h', 'multiplicity': 1},
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'D^(1)',
                'terms': [
                    {'irrep': 'D^(0)', 'multiplicity': 1},
                    {'irrep': 'D^(1)', 'multiplicity': 1},
                    {'irrep': 'D^(2)', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'D^(1)',
                'terms': [
                    {'irrep': 'D^(1/2)', 'irrep_id': 'D1h', 'multiplicity': 1},
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1},
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'D^(1)',
                'terms': [
                    {'irrep': 'D^(1)', 'multiplicity': 1},
                    {'irrep': 'D^(2)', 'multiplicity': 1},
                    {'irrep': 'D^(3)', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'D^(1)',
                'terms': [
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1},
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1},
                    {'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'D^(1)',
                'terms': [
                    {'irrep': 'D^(2)', 'multiplicity': 1},
                    {'irrep': 'D^(3)', 'multiplicity': 1},
                    {'irrep': 'D^(4)', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'D^(1)',
                'terms': [
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1},
                    {'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1},
                    {'irrep': 'D^(9/2)', 'irrep_id': 'D9h', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'D^(2)',
                'terms': [
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1},
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'D^(2)',
                'terms': [
                    {'irrep': 'D^(1)', 'multiplicity': 1},
                    {'irrep': 'D^(2)', 'multiplicity': 1},
                    {'irrep': 'D^(3)', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'D^(2)',
                'terms': [
                    {'irrep': 'D^(1/2)', 'irrep_id': 'D1h', 'multiplicity': 1},
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1},
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1},
                    {'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'D^(2)',
                'terms': [
                    {'irrep': 'D^(0)', 'multiplicity': 1},
                    {'irrep': 'D^(1)', 'multiplicity': 1},
                    {'irrep': 'D^(2)', 'multiplicity': 1},
                    {'irrep': 'D^(3)', 'multiplicity': 1},
                    {'irrep': 'D^(4)', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'D^(2)',
                'terms': [
                    {'irrep': 'D^(1/2)', 'irrep_id': 'D1h', 'multiplicity': 1},
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1},
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1},
                    {'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1},
                    {'irrep': 'D^(9/2)', 'irrep_id': 'D9h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'D^(2)',
                'terms': [
                    {'irrep': 'D^(1)', 'multiplicity': 1},
                    {'irrep': 'D^(2)', 'multiplicity': 1},
                    {'irrep': 'D^(3)', 'multiplicity': 1},
                    {'irrep': 'D^(4)', 'multiplicity': 1},
                    {'irrep': 'D^(5)', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'D^(2)',
                'terms': [
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1},
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1},
                    {'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1},
                    {'irrep': 'D^(9/2)', 'irrep_id': 'D9h', 'multiplicity': 1},
                    {'irrep': 'D^(11/2)', 'irrep_id': 'D11h', 'multiplicity': 1}
                ],
                'twoS': 7
            },
            {
                'orbital': 'D^(3)',
                'terms': [
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1},
                    {'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1}
                ],
                'twoS': 1
            },
            {
                'orbital': 'D^(3)',
                'terms': [
                    {'irrep': 'D^(2)', 'multiplicity': 1},
                    {'irrep': 'D^(3)', 'multiplicity': 1},
                    {'irrep': 'D^(4)', 'multiplicity': 1}
                ],
                'twoS': 2
            },
            {
                'orbital': 'D^(3)',
                'terms': [
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1},
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1},
                    {'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1},
                    {'irrep': 'D^(9/2)', 'irrep_id': 'D9h', 'multiplicity': 1}
                ],
                'twoS': 3
            },
            {
                'orbital': 'D^(3)',
                'terms': [
                    {'irrep': 'D^(1)', 'multiplicity': 1},
                    {'irrep': 'D^(2)', 'multiplicity': 1},
                    {'irrep': 'D^(3)', 'multiplicity': 1},
                    {'irrep': 'D^(4)', 'multiplicity': 1},
                    {'irrep': 'D^(5)', 'multiplicity': 1}
                ],
                'twoS': 4
            },
            {
                'orbital': 'D^(3)',
                'terms': [
                    {'irrep': 'D^(1/2)', 'irrep_id': 'D1h', 'multiplicity': 1},
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1},
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1},
                    {'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1},
                    {'irrep': 'D^(9/2)', 'irrep_id': 'D9h', 'multiplicity': 1},
                    {'irrep': 'D^(11/2)', 'irrep_id': 'D11h', 'multiplicity': 1}
                ],
                'twoS': 5
            },
            {
                'orbital': 'D^(3)',
                'terms': [
                    {'irrep': 'D^(0)', 'multiplicity': 1},
                    {'irrep': 'D^(1)', 'multiplicity': 1},
                    {'irrep': 'D^(2)', 'multiplicity': 1},
                    {'irrep': 'D^(3)', 'multiplicity': 1},
                    {'irrep': 'D^(4)', 'multiplicity': 1},
                    {'irrep': 'D^(5)', 'multiplicity': 1},
                    {'irrep': 'D^(6)', 'multiplicity': 1}
                ],
                'twoS': 6
            },
            {
                'orbital': 'D^(3)',
                'terms': [
                    {'irrep': 'D^(1/2)', 'irrep_id': 'D1h', 'multiplicity': 1},
                    {'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1},
                    {'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1},
                    {'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1},
                    {'irrep': 'D^(9/2)', 'irrep_id': 'D9h', 'multiplicity': 1},
                    {'irrep': 'D^(11/2)', 'irrep_id': 'D11h', 'multiplicity': 1},
                    {'irrep': 'D^(13/2)', 'irrep_id': 'D13h', 'multiplicity': 1}
                ],
                'twoS': 7
            }
        ],
        'twoS_range': [1, 7]
    },
    'spin_orbitals': {
        'form': 'jj',
        'shells': [
            {
                'functions': ['s'],
                'l': 0,
                'shell': 's',
                'subshells': [
                    {
                        'label': 's_1/2',
                        'twoj': 1,
                        'vectors': [
                            {'components': [{'c': Rational(1,1), 'function': 's', 'twoMs': 1}], 'twoM': 1},
                            {'components': [{'c': Rational(1,1), 'function': 's', 'twoMs': -1}], 'twoM': -1}
                        ]
                    }
                ]
            },
            {
                'functions': ['p_x', 'p_y', 'p_z'],
                'l': 1,
                'shell': 'p',
                'subshells': [
                    {
                        'label': 'p_1/2',
                        'twoj': 1,
                        'vectors': [
                            {
                                'components': [
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': -1},
                                    {'c': Rational(-1,1), 'function': 'p_y', 'twoMs': -1},
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_z', 'twoMs': 1}
                                ],
                                'twoM': 1
                            },
                            {
                                'components': [
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': 1},
                                    {'c': Rational(1,1), 'function': 'p_y', 'twoMs': 1},
                                    {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_z', 'twoMs': -1}
                                ],
                                'twoM': -1
                            }
                        ]
                    },
                    {
                        'label': 'p_3/2',
                        'twoj': 3,
                        'vectors': [
                            {
                                'components': [
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': 1},
                                    {'c': Rational(-1,1), 'function': 'p_y', 'twoMs': 1}
                                ],
                                'twoM': 3
                            },
                            {
                                'components': [
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': -1},
                                    {'c': Rational(-1,1), 'function': 'p_y', 'twoMs': -1},
                                    {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_z', 'twoMs': 1}
                                ],
                                'twoM': 1
                            },
                            {
                                'components': [
                                    {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': 1},
                                    {'c': Rational(-1,1), 'function': 'p_y', 'twoMs': 1},
                                    {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_z', 'twoMs': -1}
                                ],
                                'twoM': -1
                            },
                            {
                                'components': [
                                    {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'p_x', 'twoMs': -1},
                                    {'c': Rational(-1,1), 'function': 'p_y', 'twoMs': -1}
                                ],
                                'twoM': -3
                            }
                        ]
                    }
                ]
            },
            {
                'functions': ['d_z2', 'd_x2-y2', 'd_xy', 'd_yz', 'd_zx'],
                'l': 2,
                'shell': 'd',
                'subshells': [
                    {
                        'label': 'd_3/2',
                        'twoj': 3,
                        'vectors': [
                            {
                                'components': [
                                    {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                    {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1},
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': 1},
                                    {'c': Rational(1,1), 'function': 'd_zx', 'twoMs': 1}
                                ],
                                'twoM': 3
                            },
                            {
                                'components': [
                                    {'c': Rational(-1,1), 'function': 'd_z2', 'twoMs': 1},
                                    {'c': (Rational(-3,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': -1},
                                    {'c': Rational(-3,1), 'function': 'd_zx', 'twoMs': -1}
                                ],
                                'twoM': 1
                            },
                            {
                                'components': [
                                    {'c': Rational(1,1), 'function': 'd_z2', 'twoMs': -1},
                                    {'c': (Rational(3,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': 1},
                                    {'c': Rational(-3,1), 'function': 'd_zx', 'twoMs': 1}
                                ],
                                'twoM': -1
                            },
                            {
                                'components': [
                                    {'c': Rational(-1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                    {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1},
                                    {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': -1},
                                    {'c': Rational(1,1), 'function': 'd_zx', 'twoMs': -1}
                                ],
                                'twoM': -3
                            }
                        ]
                    },
                    {
                        'label': 'd_5/2',
                        'twoj': 5,
                        'vectors': [
                            {
                                'components': [
                                    {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                    {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1}
                                ],
                                'twoM': 5
                            },
                            {
                                'components': [
                                    {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                    {'c': (Rational(2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1},
                                    {'c': (Rational(-4,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': 1},
                                    {'c': Rational(-4,1), 'function': 'd_zx', 'twoMs': 1}
                                ],
                                'twoM': 3
                            },
                            {
                                'components': [
                                    {'c': Rational(1,1), 'function': 'd_z2', 'twoMs': 1},
                                    {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': -1},
                                    {'c': Rational(-2,1), 'function': 'd_zx', 'twoMs': -1}
                                ],
                                'twoM': 1
                            },
                            {
                                'components': [
                                    {'c': Rational(1,1), 'function': 'd_z2', 'twoMs': -1},
                                    {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': 1},
                                    {'c': Rational(2,1), 'function': 'd_zx', 'twoMs': 1}
                                ],
                                'twoM': -1
                            },
                            {
                                'components': [
                                    {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': 1},
                                    {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': 1},
                                    {'c': (Rational(-4,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_yz', 'twoMs': -1},
                                    {'c': Rational(4,1), 'function': 'd_zx', 'twoMs': -1}
                                ],
                                'twoM': -3
                            },
                            {
                                'components': [
                                    {'c': Rational(1,1), 'function': 'd_x2-y2', 'twoMs': -1},
                                    {'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))), 'function': 'd_xy', 'twoMs': -1}
                                ],
                                'twoM': -5
                            }
                        ]
                    }
                ]
            },
            {
                'functions': ['f_z3', 'f_xz2', 'f_yz2', 'f_z(x2-y2)', 'f_xyz', 'f_x(x2-3y2)', 'f_y(3x2-y2)'],
                'l': 3,
                'shell': 'f',
                'subshells': [
                    {
                        'label': 'f_5/2',
                        'twoj': 5,
                        'vectors': [
                            {
                                'components': [
                                    {
                                        'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_z(x2-y2)',
                                        'twoMs': 1
                                    },
                                    {'c': Rational(-2,1), 'function': 'f_xyz', 'twoMs': 1},
                                    {
                                        'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_x(x2-3y2)',
                                        'twoMs': -1
                                    },
                                    {'c': Rational(-1,1), 'function': 'f_y(3x2-y2)', 'twoMs': -1}
                                ],
                                'twoM': 5
                            },
                            {
                                'components': [
                                    {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': 1},
                                    {'c': Rational(1,1), 'function': 'f_yz2', 'twoMs': 1},
                                    {
                                        'c': (Rational(-5,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_z(x2-y2)',
                                        'twoMs': -1
                                    },
                                    {'c': Rational(10,1), 'function': 'f_xyz', 'twoMs': -1}
                                ],
                                'twoM': 3
                            },
                            {
                                'components': [
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_z3', 'twoMs': 1},
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': -1},
                                    {'c': Rational(-1,1), 'function': 'f_yz2', 'twoMs': -1}
                                ],
                                'twoM': 1
                            },
                            {
                                'components': [
                                    {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_z3', 'twoMs': -1},
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': 1},
                                    {'c': Rational(1,1), 'function': 'f_yz2', 'twoMs': 1}
                                ],
                                'twoM': -1
                            },
                            {
                                'components': [
                                    {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': -1},
                                    {'c': Rational(-1,1), 'function': 'f_yz2', 'twoMs': -1},
                                    {
                                        'c': (Rational(5,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_z(x2-y2)',
                                        'twoMs': 1
                                    },
                                    {'c': Rational(10,1), 'function': 'f_xyz', 'twoMs': 1}
                                ],
                                'twoM': -3
                            },
                            {
                                'components': [
                                    {
                                        'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_z(x2-y2)',
                                        'twoMs': -1
                                    },
                                    {'c': Rational(-2,1), 'function': 'f_xyz', 'twoMs': -1},
                                    {
                                        'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_x(x2-3y2)',
                                        'twoMs': 1
                                    },
                                    {'c': Rational(1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1}
                                ],
                                'twoM': -5
                            }
                        ]
                    },
                    {
                        'label': 'f_7/2',
                        'twoj': 7,
                        'vectors': [
                            {
                                'components': [
                                    {
                                        'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_x(x2-3y2)',
                                        'twoMs': 1
                                    },
                                    {'c': Rational(-1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1}
                                ],
                                'twoM': 7
                            },
                            {
                                'components': [
                                    {
                                        'c': (Rational(-6,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_z(x2-y2)',
                                        'twoMs': 1
                                    },
                                    {'c': Rational(12,1), 'function': 'f_xyz', 'twoMs': 1},
                                    {
                                        'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_x(x2-3y2)',
                                        'twoMs': -1
                                    },
                                    {'c': Rational(-1,1), 'function': 'f_y(3x2-y2)', 'twoMs': -1}
                                ],
                                'twoM': 5
                            },
                            {
                                'components': [
                                    {'c': (Rational(1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': 1},
                                    {'c': Rational(-1,1), 'function': 'f_yz2', 'twoMs': 1},
                                    {
                                        'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_z(x2-y2)',
                                        'twoMs': -1
                                    },
                                    {'c': Rational(4,1), 'function': 'f_xyz', 'twoMs': -1}
                                ],
                                'twoM': 3
                            },
                            {
                                'components': [
                                    {'c': (Rational(-4,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_z3', 'twoMs': 1},
                                    {'c': (Rational(3,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': -1},
                                    {'c': Rational(-3,1), 'function': 'f_yz2', 'twoMs': -1}
                                ],
                                'twoM': 1
                            },
                            {
                                'components': [
                                    {'c': (Rational(-4,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_z3', 'twoMs': -1},
                                    {'c': (Rational(-3,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': 1},
                                    {'c': Rational(-3,1), 'function': 'f_yz2', 'twoMs': 1}
                                ],
                                'twoM': -1
                            },
                            {
                                'components': [
                                    {'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))), 'function': 'f_xz2', 'twoMs': -1},
                                    {'c': Rational(-1,1), 'function': 'f_yz2', 'twoMs': -1},
                                    {
                                        'c': (Rational(-2,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_z(x2-y2)',
                                        'twoMs': 1
                                    },
                                    {'c': Rational(-4,1), 'function': 'f_xyz', 'twoMs': 1}
                                ],
                                'twoM': -3
                            },
                            {
                                'components': [
                                    {
                                        'c': (Rational(-6,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_z(x2-y2)',
                                        'twoMs': -1
                                    },
                                    {'c': Rational(-12,1), 'function': 'f_xyz', 'twoMs': -1},
                                    {
                                        'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_x(x2-3y2)',
                                        'twoMs': 1
                                    },
                                    {'c': Rational(-1,1), 'function': 'f_y(3x2-y2)', 'twoMs': 1}
                                ],
                                'twoM': -5
                            },
                            {
                                'components': [
                                    {
                                        'c': (Rational(-1,1)*exp(2*pi*I*Rational(1,4))),
                                        'function': 'f_x(x2-3y2)',
                                        'twoMs': -1
                                    },
                                    {'c': Rational(-1,1), 'function': 'f_y(3x2-y2)', 'twoMs': -1}
                                ],
                                'twoM': -7
                            }
                        ]
                    }
                ]
            }
        ]
    },
    'subduction_basis': {
        'allowed_m': {
            'families': [{'family': 'Dhalf', 'label_template': 'D^(j)', 'twoM': '2j, 2j-2, ..., -2j'}]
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
            'multiplicity': [{'family': 'Dhalf', 'label_template': 'D^(j)', 'multiplicity': '1'}],
            'structure_theorem': 'D^(J,p)|SU(2) = D^(J) (Pin^-(3): D^(J,p)): the 2J+1 kets |J,m> are the partners of one block, mu = J - m + 1'
        },
        'enumerated': {
            'block_count': 11,
            'blocks': [
                {
                    'dim': 2,
                    'irrep': 'D^(1/2)',
                    'irrep_id': 'D1h',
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
                    'irrep': 'D^(3/2)',
                    'irrep_id': 'D3h',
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
                    'irrep': 'D^(5/2)',
                    'irrep_id': 'D5h',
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
                    'irrep': 'D^(7/2)',
                    'irrep_id': 'D7h',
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
                    'irrep': 'D^(9/2)',
                    'irrep_id': 'D9h',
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
                    'irrep': 'D^(11/2)',
                    'irrep_id': 'D11h',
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
                    'irrep': 'D^(13/2)',
                    'irrep_id': 'D13h',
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
                    'irrep': 'D^(15/2)',
                    'irrep_id': 'D15h',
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
                    'irrep': 'D^(17/2)',
                    'irrep_id': 'D17h',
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
                    'irrep': 'D^(19/2)',
                    'irrep_id': 'D19h',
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
                    'irrep': 'D^(21/2)',
                    'irrep_id': 'D21h',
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
                    'family': 'Dhalf',
                    'label_template': 'D^(j)',
                    'numerator': 't^(2j)'
                }
            ]
        },
        'integer_J': 'rotation/SO3#/subduction_basis',
        'status': 'closed-form'
    },
    'subduction_parent': {
        'domain': 'half-integer J',
        'instances': [
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(1/2)', 'irrep_id': 'D1h', 'multiplicity': 1}],
                'twoJ': 1
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(1/2)', 'irrep_id': 'D1h', 'multiplicity': 1}],
                'twoJ': 1
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1}],
                'twoJ': 3
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(3/2)', 'irrep_id': 'D3h', 'multiplicity': 1}],
                'twoJ': 3
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1}],
                'twoJ': 5
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(5/2)', 'irrep_id': 'D5h', 'multiplicity': 1}],
                'twoJ': 5
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1}],
                'twoJ': 7
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(7/2)', 'irrep_id': 'D7h', 'multiplicity': 1}],
                'twoJ': 7
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(9/2)', 'irrep_id': 'D9h', 'multiplicity': 1}],
                'twoJ': 9
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(9/2)', 'irrep_id': 'D9h', 'multiplicity': 1}],
                'twoJ': 9
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(11/2)', 'irrep_id': 'D11h', 'multiplicity': 1}],
                'twoJ': 11
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(11/2)', 'irrep_id': 'D11h', 'multiplicity': 1}],
                'twoJ': 11
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(13/2)', 'irrep_id': 'D13h', 'multiplicity': 1}],
                'twoJ': 13
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(13/2)', 'irrep_id': 'D13h', 'multiplicity': 1}],
                'twoJ': 13
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(15/2)', 'irrep_id': 'D15h', 'multiplicity': 1}],
                'twoJ': 15
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(15/2)', 'irrep_id': 'D15h', 'multiplicity': 1}],
                'twoJ': 15
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(17/2)', 'irrep_id': 'D17h', 'multiplicity': 1}],
                'twoJ': 17
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(17/2)', 'irrep_id': 'D17h', 'multiplicity': 1}],
                'twoJ': 17
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(19/2)', 'irrep_id': 'D19h', 'multiplicity': 1}],
                'twoJ': 19
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(19/2)', 'irrep_id': 'D19h', 'multiplicity': 1}],
                'twoJ': 19
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(21/2)', 'irrep_id': 'D21h', 'multiplicity': 1}],
                'twoJ': 21
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(21/2)', 'irrep_id': 'D21h', 'multiplicity': 1}],
                'twoJ': 21
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(23/2)', 'irrep_id': 'D23h', 'multiplicity': 1}],
                'twoJ': 23
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(23/2)', 'irrep_id': 'D23h', 'multiplicity': 1}],
                'twoJ': 23
            },
            {
                'parity': 1,
                'terms': [{'irrep': 'D^(25/2)', 'irrep_id': 'D25h', 'multiplicity': 1}],
                'twoJ': 25
            },
            {
                'parity': -1,
                'terms': [{'irrep': 'D^(25/2)', 'irrep_id': 'D25h', 'multiplicity': 1}],
                'twoJ': 25
            }
        ],
        'integer_J': 'rotation/SO3#/subduction_o3',
        'rule': 'D^(J,p) | SU(2) = D^(J)   [independent of p]',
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
                    'variable': 't^(2J)'
                },
                'subgroup': {'double_class': '2Cinf', 'symbol': '2C_inf'},
                'sum': {'from': '-J', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J) | 2C_inf = sum_{n=1/2..J} (1E_n + 2E_n): |J,m> spans 1E_m for m > 0 and 2E_(-m) for m < 0'
            },
            {
                'cases': [{'if': 'm > 0', 'terms': ['E_{m}']}],
                'generating_function': {
                    'families': [
                        {'denominator': [2], 'family': 'Eh', 'label_template': 'E_n', 'numerator': 't^(2n)'}
                    ],
                    'variable': 't^(2J)'
                },
                'subgroup': {'double_class': '2Dinf', 'symbol': '2D_inf'},
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J) | 2D_inf = sum_{n=1/2..J} E_n: the kets |J,-n>, |J,n> span E_n'
            }
        ],
        'count': {'continuous': 2, 'exceptional': 3, 'families': 2},
        'exceptional': [
            {
                'generating_function': 'double/2T#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2T', 'order': 24, 'symbol': '2T'}
            },
            {
                'generating_function': 'double/2O#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2O', 'order': 48, 'symbol': '2O'}
            },
            {
                'generating_function': 'double/2I#/subduction_basis/generating_function',
                'subgroup': {'double_class': '2I', 'order': 120, 'symbol': '2I'}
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
                        {'if': '0 < q < N/2', 'irrep': '1E_{q}', 'numerator': 't^(2q) + t^(2N-2q)'},
                        {'if': 'N odd', 'irrep': 'A_{N/2}', 'numerator': '2*t^N'},
                        {'if': '0 < q < N/2', 'irrep': '2E_{q}', 'numerator': 't^(2q) + t^(2N-2q)'}
                    ],
                    'variable': 't^(2J)'
                },
                'q': 'm mod N',
                'sum': {'from': '-J', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J) | 2C_N = sum_{m=-J..J} G(q), q = m mod N (0 < q < N); G(q) = 1E_q if q < N/2, A_(N/2) if q = N/2, 2E_(N-q) if q > N/2'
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
                    'variable': 't^(2J)'
                },
                'q': 'm mod N',
                'sum': {'from': '1/2', 'symbol': 'm', 'to': 'J'},
                'text': 'D^(J) | 2D_N = sum_{m=1/2..J} G(q), q = m mod N (0 < q < N); G(q) = E_m with m = min(q, N - q) if q != N/2, 1E_(N/2) + 2E_(N/2) if q = N/2'
            }
        ],
        'integer_J': 'rotation/SO3#/subduction_rules',
        'sections': "a section C_N (N odd) is restricted as its preimage 2C_N, each spinor irrep of 2C_N renamed by the section's record (double/CONVENTIONS.md section 27)"
    },
    'subgroup_classes': {
        'continuous': [
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/continuous/0',
                'subgroup': {'double_class': '2Cinf', 'symbol': '2C_inf'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/continuous/1',
                'subgroup': {'double_class': '2Dinf', 'symbol': '2D_inf'}
            }
        ],
        'count': {'continuous': 2, 'finite': 32},
        'finite': [
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': 'SU(2)'},
                'class_size': 1,
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': 'SU(2)'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/0',
                'subgroup': {'N': 1, 'double_class': '2C1', 'family': 'Cn', 'order': 2, 'symbol': '2C_1'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': 'SU(2)'},
                'class_size': 1,
                'normal': True,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': 'SU(2)'},
                'section_of': 'double/2C1#',
                'subgroup': {'N': 1, 'double_class': 'C1', 'family': 'Cn', 'order': 1, 'symbol': 'C_1'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/1',
                'subgroup': {'N': 2, 'double_class': '2C2', 'family': 'Cn', 'order': 4, 'symbol': '2C_2'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/2',
                'subgroup': {'N': 3, 'double_class': '2C3', 'family': 'Cn', 'order': 6, 'symbol': '2C_3'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'section_of': 'double/2C3#',
                'subgroup': {'N': 3, 'double_class': 'C3', 'family': 'Cn', 'order': 3, 'symbol': 'C_3'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/3',
                'subgroup': {'N': 4, 'double_class': '2C4', 'family': 'Cn', 'order': 8, 'symbol': '2C_4'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/4',
                'subgroup': {'N': 5, 'double_class': '2C5', 'family': 'Cn', 'order': 10, 'symbol': '2C_5'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'section_of': 'double/2C5#',
                'subgroup': {'N': 5, 'double_class': 'C5', 'family': 'Cn', 'order': 5, 'symbol': 'C_5'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/5',
                'subgroup': {'N': 6, 'double_class': '2C6', 'family': 'Cn', 'order': 12, 'symbol': '2C_6'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/6',
                'subgroup': {'N': 7, 'double_class': '2C7', 'family': 'Cn', 'order': 14, 'symbol': '2C_7'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'section_of': 'double/2C7#',
                'subgroup': {'N': 7, 'double_class': 'C7', 'family': 'Cn', 'order': 7, 'symbol': 'C_7'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/7',
                'subgroup': {'N': 8, 'double_class': '2C8', 'family': 'Cn', 'order': 16, 'symbol': '2C_8'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/8',
                'subgroup': {'N': 9, 'double_class': '2C9', 'family': 'Cn', 'order': 18, 'symbol': '2C_9'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'section_of': 'double/2C9#',
                'subgroup': {'N': 9, 'double_class': 'C9', 'family': 'Cn', 'order': 9, 'symbol': 'C_9'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/9',
                'subgroup': {'N': 10, 'double_class': '2C10', 'family': 'Cn', 'order': 20, 'symbol': '2C_10'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/10',
                'subgroup': {'N': 11, 'double_class': '2C11', 'family': 'Cn', 'order': 22, 'symbol': '2C_11'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'section_of': 'double/2C11#',
                'subgroup': {'N': 11, 'double_class': 'C11', 'family': 'Cn', 'order': 11, 'symbol': 'C_11'}
            },
            {
                'centralizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2C_inf'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': {'reason': 'continuous-group', 'value': None}, 'symbol': '2D_inf'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/11',
                'subgroup': {'N': 12, 'double_class': '2C12', 'family': 'Cn', 'order': 24, 'symbol': '2C_12'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 48, 'symbol': '2O'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/12',
                'subgroup': {'N': 2, 'double_class': '2D2', 'family': 'Dn', 'order': 8, 'symbol': '2D_2'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 24, 'symbol': '2D_6'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/13',
                'subgroup': {'N': 3, 'double_class': '2D3', 'family': 'Dn', 'order': 12, 'symbol': '2D_3'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 32, 'symbol': '2D_8'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/14',
                'subgroup': {'N': 4, 'double_class': '2D4', 'family': 'Dn', 'order': 16, 'symbol': '2D_4'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 40, 'symbol': '2D_10'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/15',
                'subgroup': {'N': 5, 'double_class': '2D5', 'family': 'Dn', 'order': 20, 'symbol': '2D_5'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 48, 'symbol': '2D_12'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/16',
                'subgroup': {'N': 6, 'double_class': '2D6', 'family': 'Dn', 'order': 24, 'symbol': '2D_6'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 56, 'symbol': '2D_14'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/17',
                'subgroup': {'N': 7, 'double_class': '2D7', 'family': 'Dn', 'order': 28, 'symbol': '2D_7'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 64, 'symbol': '2D_16'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/18',
                'subgroup': {'N': 8, 'double_class': '2D8', 'family': 'Dn', 'order': 32, 'symbol': '2D_8'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 72, 'symbol': '2D_18'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/19',
                'subgroup': {'N': 9, 'double_class': '2D9', 'family': 'Dn', 'order': 36, 'symbol': '2D_9'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 80, 'symbol': '2D_20'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/20',
                'subgroup': {'N': 10, 'double_class': '2D10', 'family': 'Dn', 'order': 40, 'symbol': '2D_10'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 88, 'symbol': '2D_22'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/21',
                'subgroup': {'N': 11, 'double_class': '2D11', 'family': 'Dn', 'order': 44, 'symbol': '2D_11'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 96, 'symbol': '2D_24'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/22',
                'subgroup': {'N': 12, 'double_class': '2D12', 'family': 'Dn', 'order': 48, 'symbol': '2D_12'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 48, 'symbol': '2O'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/23',
                'subgroup': {'N': None, 'double_class': '2T', 'family': None, 'order': 24, 'symbol': '2T'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 48, 'symbol': '2O'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/24',
                'subgroup': {'N': None, 'double_class': '2O', 'family': None, 'order': 48, 'symbol': '2O'}
            },
            {
                'centralizer': {'order': 2, 'symbol': '2C_1'},
                'class_size': {'reason': 'continuous-group', 'value': None},
                'normal': False,
                'normalizer': {'order': 120, 'symbol': '2I'},
                'preimage_of': 'rotation/SO3#/subgroup_classes/finite/25',
                'subgroup': {'N': None, 'double_class': '2I', 'family': None, 'order': 120, 'symbol': '2I'}
            }
        ]
    },
    'vector_series': [
        {
            'bivariate': [
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 2, '2,1': 2, '2,2': 3, '3,1': 2},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 2, '2,1': 2, '2,2': 3, '3,1': 2},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 2, '1,2': 2, '1,3': 2, '2,1': 2, '2,2': 3, '3,1': 2},
                    'vectors': ['axial', 'axial']
                }
            ],
            'index': '1/2',
            'level': 'Dhalf',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1]},
                'polar': {'denominator': [1], 'numerator': [1]}
            }
        },
        {
            'bivariate': [
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 5, '2,1': 4, '2,2': 7, '3,1': 5},
                    'vectors': ['polar', 'polar']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 5, '2,1': 4, '2,2': 7, '3,1': 5},
                    'vectors': ['polar', 'axial']
                },
                {
                    'counts': {'1,1': 3, '1,2': 4, '1,3': 5, '2,1': 4, '2,2': 7, '3,1': 5},
                    'vectors': ['axial', 'axial']
                }
            ],
            'index': '3/2',
            'level': 'Dhalf',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1, 0, 1]},
                'polar': {'denominator': [1], 'numerator': [1, 0, 1]}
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
            'index': '5/2',
            'level': 'Dhalf',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1]},
                'polar': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1]}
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
            'index': '7/2',
            'level': 'Dhalf',
            'series': {
                'axial': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1, 0, 1]},
                'polar': {'denominator': [1], 'numerator': [1, 0, 1, 0, 1, 0, 1]}
            }
        }
    ],
    'wigner_d': {
        'd_formula': "d^J_{m'm}(beta) = sum_sigma (-1)^{m'-m+sigma} sqrt((J+m')! (J-m')! (J+m)! (J-m)!) / ((J+m-sigma)! sigma! (m'-m+sigma)! (J-m'-sigma)!) c^{2J+m-m'-2sigma} s^{m'-m+2sigma}, c = cos(beta/2), s = sin(beta/2), over the sigma for which every factorial argument is >= 0",
        'd_symbol': "d^J_{m'm}(beta) = <J m'| exp(-i beta J_y) |J m> (Varshalovich, Moskalev and Khersonskii 1988, section 4.3)",
        'integer_j': 'rotation/SO3#/character_functions/irrep_families/0/matrices/general_element/euler/d',
        'tables': [
            {
                'entries': [
                    [
                        {'terms': [{'c': 1, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 1}]},
                        {'terms': [{'c': 1, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 1
            },
            {
                'entries': [
                    [
                        {'terms': [{'c': 3, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(3,1)), 's': 1}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(3,1)), 's': 2}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 3}]}
                    ],
                    [
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(3,1)), 's': 1}]},
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 1, 'coefficient': Rational(-2,1), 's': 2}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(-2,1), 's': 1},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 3}
                            ]
                        },
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(3,1)), 's': 2}]}
                    ],
                    [
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(3,1)), 's': 2}]},
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(2,1), 's': 1},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 1, 'coefficient': Rational(-2,1), 's': 2}
                            ]
                        },
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(3,1)), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 3}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(3,1)), 's': 2}]},
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(3,1)), 's': 1}]},
                        {'terms': [{'c': 3, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 3
            },
            {
                'entries': [
                    [
                        {'terms': [{'c': 5, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(5,1)), 's': 1}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(10,1)), 's': 2}]},
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(10,1)), 's': 3}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(5,1)), 's': 4}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 5}]}
                    ],
                    [
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(5,1)), 's': 1}]},
                        {
                            'terms': [
                                {'c': 5, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 3, 'coefficient': Rational(-4,1), 's': 2}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(8,1)), 's': 1},
                                {'c': 2, 'coefficient': sqrt(Rational(18,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(18,1)), 's': 2},
                                {'c': 1, 'coefficient': -sqrt(Rational(8,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(-4,1), 's': 3},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 5}
                            ]
                        },
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(5,1)), 's': 4}]}
                    ],
                    [
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(10,1)), 's': 2}]},
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(8,1)), 's': 1},
                                {'c': 2, 'coefficient': -sqrt(Rational(18,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 3, 'coefficient': Rational(-6,1), 's': 2},
                                {'c': 1, 'coefficient': Rational(3,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(-3,1), 's': 1},
                                {'c': 2, 'coefficient': Rational(6,1), 's': 3},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(18,1)), 's': 2},
                                {'c': 1, 'coefficient': -sqrt(Rational(8,1)), 's': 4}
                            ]
                        },
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(10,1)), 's': 3}]}
                    ],
                    [
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(10,1)), 's': 3}]},
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(18,1)), 's': 2},
                                {'c': 1, 'coefficient': -sqrt(Rational(8,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(3,1), 's': 1},
                                {'c': 2, 'coefficient': Rational(-6,1), 's': 3},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 3, 'coefficient': Rational(-6,1), 's': 2},
                                {'c': 1, 'coefficient': Rational(3,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(8,1)), 's': 1},
                                {'c': 2, 'coefficient': sqrt(Rational(18,1)), 's': 3}
                            ]
                        },
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(10,1)), 's': 2}]}
                    ],
                    [
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(5,1)), 's': 4}]},
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(4,1), 's': 3},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(18,1)), 's': 2},
                                {'c': 1, 'coefficient': -sqrt(Rational(8,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(8,1)), 's': 1},
                                {'c': 2, 'coefficient': -sqrt(Rational(18,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 3, 'coefficient': Rational(-4,1), 's': 2}
                            ]
                        },
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(5,1)), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 5}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(5,1)), 's': 4}]},
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(10,1)), 's': 3}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(10,1)), 's': 2}]},
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(5,1)), 's': 1}]},
                        {'terms': [{'c': 5, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 5
            },
            {
                'entries': [
                    [
                        {'terms': [{'c': 7, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(7,1)), 's': 1}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(21,1)), 's': 2}]},
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(35,1)), 's': 3}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(35,1)), 's': 4}]},
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(21,1)), 's': 5}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(7,1)), 's': 6}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 7}]}
                    ],
                    [
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(7,1)), 's': 1}]},
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 5, 'coefficient': Rational(-6,1), 's': 2}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(12,1)), 's': 1},
                                {'c': 4, 'coefficient': sqrt(Rational(75,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(45,1)), 's': 2},
                                {'c': 3, 'coefficient': -sqrt(Rational(80,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(80,1)), 's': 3},
                                {'c': 2, 'coefficient': sqrt(Rational(45,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(75,1)), 's': 4},
                                {'c': 1, 'coefficient': -sqrt(Rational(12,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(-6,1), 's': 5},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 7}
                            ]
                        },
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(7,1)), 's': 6}]}
                    ],
                    [
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(21,1)), 's': 2}]},
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(12,1)), 's': 1},
                                {'c': 4, 'coefficient': -sqrt(Rational(75,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 5, 'coefficient': Rational(-10,1), 's': 2},
                                {'c': 3, 'coefficient': Rational(10,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(15,1)), 's': 1},
                                {'c': 4, 'coefficient': sqrt(Rational(240,1)), 's': 3},
                                {'c': 2, 'coefficient': -sqrt(Rational(60,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(60,1)), 's': 2},
                                {'c': 3, 'coefficient': -sqrt(Rational(240,1)), 's': 4},
                                {'c': 1, 'coefficient': sqrt(Rational(15,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(-10,1), 's': 3},
                                {'c': 2, 'coefficient': Rational(10,1), 's': 5},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(75,1)), 's': 4},
                                {'c': 1, 'coefficient': -sqrt(Rational(12,1)), 's': 6}
                            ]
                        },
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(21,1)), 's': 5}]}
                    ],
                    [
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(35,1)), 's': 3}]},
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(45,1)), 's': 2},
                                {'c': 3, 'coefficient': -sqrt(Rational(80,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(15,1)), 's': 1},
                                {'c': 4, 'coefficient': -sqrt(Rational(240,1)), 's': 3},
                                {'c': 2, 'coefficient': sqrt(Rational(60,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 5, 'coefficient': Rational(-12,1), 's': 2},
                                {'c': 3, 'coefficient': Rational(18,1), 's': 4},
                                {'c': 1, 'coefficient': Rational(-4,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(-4,1), 's': 1},
                                {'c': 4, 'coefficient': Rational(18,1), 's': 3},
                                {'c': 2, 'coefficient': Rational(-12,1), 's': 5},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(60,1)), 's': 2},
                                {'c': 3, 'coefficient': -sqrt(Rational(240,1)), 's': 4},
                                {'c': 1, 'coefficient': sqrt(Rational(15,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(80,1)), 's': 3},
                                {'c': 2, 'coefficient': sqrt(Rational(45,1)), 's': 5}
                            ]
                        },
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(35,1)), 's': 4}]}
                    ],
                    [
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(35,1)), 's': 4}]},
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(80,1)), 's': 3},
                                {'c': 2, 'coefficient': -sqrt(Rational(45,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(60,1)), 's': 2},
                                {'c': 3, 'coefficient': -sqrt(Rational(240,1)), 's': 4},
                                {'c': 1, 'coefficient': sqrt(Rational(15,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(4,1), 's': 1},
                                {'c': 4, 'coefficient': Rational(-18,1), 's': 3},
                                {'c': 2, 'coefficient': Rational(12,1), 's': 5},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 5, 'coefficient': Rational(-12,1), 's': 2},
                                {'c': 3, 'coefficient': Rational(18,1), 's': 4},
                                {'c': 1, 'coefficient': Rational(-4,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(15,1)), 's': 1},
                                {'c': 4, 'coefficient': sqrt(Rational(240,1)), 's': 3},
                                {'c': 2, 'coefficient': -sqrt(Rational(60,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(45,1)), 's': 2},
                                {'c': 3, 'coefficient': -sqrt(Rational(80,1)), 's': 4}
                            ]
                        },
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(35,1)), 's': 3}]}
                    ],
                    [
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(21,1)), 's': 5}]},
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(75,1)), 's': 4},
                                {'c': 1, 'coefficient': -sqrt(Rational(12,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(10,1), 's': 3},
                                {'c': 2, 'coefficient': Rational(-10,1), 's': 5},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(60,1)), 's': 2},
                                {'c': 3, 'coefficient': -sqrt(Rational(240,1)), 's': 4},
                                {'c': 1, 'coefficient': sqrt(Rational(15,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(15,1)), 's': 1},
                                {'c': 4, 'coefficient': -sqrt(Rational(240,1)), 's': 3},
                                {'c': 2, 'coefficient': sqrt(Rational(60,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 5, 'coefficient': Rational(-10,1), 's': 2},
                                {'c': 3, 'coefficient': Rational(10,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(12,1)), 's': 1},
                                {'c': 4, 'coefficient': sqrt(Rational(75,1)), 's': 3}
                            ]
                        },
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(21,1)), 's': 2}]}
                    ],
                    [
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(7,1)), 's': 6}]},
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(6,1), 's': 5},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(75,1)), 's': 4},
                                {'c': 1, 'coefficient': -sqrt(Rational(12,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(80,1)), 's': 3},
                                {'c': 2, 'coefficient': -sqrt(Rational(45,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(45,1)), 's': 2},
                                {'c': 3, 'coefficient': -sqrt(Rational(80,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(12,1)), 's': 1},
                                {'c': 4, 'coefficient': -sqrt(Rational(75,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 5, 'coefficient': Rational(-6,1), 's': 2}
                            ]
                        },
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(7,1)), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 7}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(7,1)), 's': 6}]},
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(21,1)), 's': 5}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(35,1)), 's': 4}]},
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(35,1)), 's': 3}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(21,1)), 's': 2}]},
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(7,1)), 's': 1}]},
                        {'terms': [{'c': 7, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 7
            },
            {
                'entries': [
                    [
                        {'terms': [{'c': 9, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 8, 'coefficient': Rational(-3,1), 's': 1}]},
                        {'terms': [{'c': 7, 'coefficient': Rational(6,1), 's': 2}]},
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(84,1)), 's': 3}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(126,1)), 's': 4}]},
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(126,1)), 's': 5}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(84,1)), 's': 6}]},
                        {'terms': [{'c': 2, 'coefficient': Rational(-6,1), 's': 7}]},
                        {'terms': [{'c': 1, 'coefficient': Rational(3,1), 's': 8}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 9}]}
                    ],
                    [
                        {'terms': [{'c': 8, 'coefficient': Rational(3,1), 's': 1}]},
                        {
                            'terms': [
                                {'c': 9, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 7, 'coefficient': Rational(-8,1), 's': 2}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(-4,1), 's': 1},
                                {'c': 6, 'coefficient': Rational(14,1), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(84,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(336,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(224,1)), 's': 3},
                                {'c': 4, 'coefficient': sqrt(Rational(350,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(350,1)), 's': 4},
                                {'c': 3, 'coefficient': -sqrt(Rational(224,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(336,1)), 's': 5},
                                {'c': 2, 'coefficient': sqrt(Rational(84,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(14,1), 's': 6},
                                {'c': 1, 'coefficient': Rational(-4,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(-8,1), 's': 7},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 9}
                            ]
                        },
                        {'terms': [{'c': 1, 'coefficient': Rational(3,1), 's': 8}]}
                    ],
                    [
                        {'terms': [{'c': 7, 'coefficient': Rational(6,1), 's': 2}]},
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(4,1), 's': 1},
                                {'c': 6, 'coefficient': Rational(-14,1), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 7, 'coefficient': Rational(-14,1), 's': 2},
                                {'c': 5, 'coefficient': Rational(21,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(21,1)), 's': 1},
                                {'c': 6, 'coefficient': sqrt(Rational(756,1)), 's': 3},
                                {'c': 4, 'coefficient': -sqrt(Rational(525,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(126,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(1400,1)), 's': 4},
                                {'c': 3, 'coefficient': sqrt(Rational(350,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(350,1)), 's': 3},
                                {'c': 4, 'coefficient': sqrt(Rational(1400,1)), 's': 5},
                                {'c': 2, 'coefficient': -sqrt(Rational(126,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(525,1)), 's': 4},
                                {'c': 3, 'coefficient': -sqrt(Rational(756,1)), 's': 6},
                                {'c': 1, 'coefficient': sqrt(Rational(21,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(-21,1), 's': 5},
                                {'c': 2, 'coefficient': Rational(14,1), 's': 7},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(14,1), 's': 6},
                                {'c': 1, 'coefficient': Rational(-4,1), 's': 8}
                            ]
                        },
                        {'terms': [{'c': 2, 'coefficient': Rational(-6,1), 's': 7}]}
                    ],
                    [
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(84,1)), 's': 3}]},
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(84,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(336,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(21,1)), 's': 1},
                                {'c': 6, 'coefficient': -sqrt(Rational(756,1)), 's': 3},
                                {'c': 4, 'coefficient': sqrt(Rational(525,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 7, 'coefficient': Rational(-18,1), 's': 2},
                                {'c': 5, 'coefficient': Rational(45,1), 's': 4},
                                {'c': 3, 'coefficient': Rational(-20,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(24,1)), 's': 1},
                                {'c': 6, 'coefficient': sqrt(Rational(1350,1)), 's': 3},
                                {'c': 4, 'coefficient': -sqrt(Rational(2400,1)), 's': 5},
                                {'c': 2, 'coefficient': sqrt(Rational(150,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(150,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(2400,1)), 's': 4},
                                {'c': 3, 'coefficient': sqrt(Rational(1350,1)), 's': 6},
                                {'c': 1, 'coefficient': -sqrt(Rational(24,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(-20,1), 's': 3},
                                {'c': 4, 'coefficient': Rational(45,1), 's': 5},
                                {'c': 2, 'coefficient': Rational(-18,1), 's': 7},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(525,1)), 's': 4},
                                {'c': 3, 'coefficient': -sqrt(Rational(756,1)), 's': 6},
                                {'c': 1, 'coefficient': sqrt(Rational(21,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(336,1)), 's': 5},
                                {'c': 2, 'coefficient': sqrt(Rational(84,1)), 's': 7}
                            ]
                        },
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(84,1)), 's': 6}]}
                    ],
                    [
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(126,1)), 's': 4}]},
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(224,1)), 's': 3},
                                {'c': 4, 'coefficient': -sqrt(Rational(350,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(126,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(1400,1)), 's': 4},
                                {'c': 3, 'coefficient': sqrt(Rational(350,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(24,1)), 's': 1},
                                {'c': 6, 'coefficient': -sqrt(Rational(1350,1)), 's': 3},
                                {'c': 4, 'coefficient': sqrt(Rational(2400,1)), 's': 5},
                                {'c': 2, 'coefficient': -sqrt(Rational(150,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 7, 'coefficient': Rational(-20,1), 's': 2},
                                {'c': 5, 'coefficient': Rational(60,1), 's': 4},
                                {'c': 3, 'coefficient': Rational(-40,1), 's': 6},
                                {'c': 1, 'coefficient': Rational(5,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(-5,1), 's': 1},
                                {'c': 6, 'coefficient': Rational(40,1), 's': 3},
                                {'c': 4, 'coefficient': Rational(-60,1), 's': 5},
                                {'c': 2, 'coefficient': Rational(20,1), 's': 7},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(150,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(2400,1)), 's': 4},
                                {'c': 3, 'coefficient': sqrt(Rational(1350,1)), 's': 6},
                                {'c': 1, 'coefficient': -sqrt(Rational(24,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(350,1)), 's': 3},
                                {'c': 4, 'coefficient': sqrt(Rational(1400,1)), 's': 5},
                                {'c': 2, 'coefficient': -sqrt(Rational(126,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(350,1)), 's': 4},
                                {'c': 3, 'coefficient': -sqrt(Rational(224,1)), 's': 6}
                            ]
                        },
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(126,1)), 's': 5}]}
                    ],
                    [
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(126,1)), 's': 5}]},
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(350,1)), 's': 4},
                                {'c': 3, 'coefficient': -sqrt(Rational(224,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(350,1)), 's': 3},
                                {'c': 4, 'coefficient': -sqrt(Rational(1400,1)), 's': 5},
                                {'c': 2, 'coefficient': sqrt(Rational(126,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(150,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(2400,1)), 's': 4},
                                {'c': 3, 'coefficient': sqrt(Rational(1350,1)), 's': 6},
                                {'c': 1, 'coefficient': -sqrt(Rational(24,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(5,1), 's': 1},
                                {'c': 6, 'coefficient': Rational(-40,1), 's': 3},
                                {'c': 4, 'coefficient': Rational(60,1), 's': 5},
                                {'c': 2, 'coefficient': Rational(-20,1), 's': 7},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 7, 'coefficient': Rational(-20,1), 's': 2},
                                {'c': 5, 'coefficient': Rational(60,1), 's': 4},
                                {'c': 3, 'coefficient': Rational(-40,1), 's': 6},
                                {'c': 1, 'coefficient': Rational(5,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(24,1)), 's': 1},
                                {'c': 6, 'coefficient': sqrt(Rational(1350,1)), 's': 3},
                                {'c': 4, 'coefficient': -sqrt(Rational(2400,1)), 's': 5},
                                {'c': 2, 'coefficient': sqrt(Rational(150,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(126,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(1400,1)), 's': 4},
                                {'c': 3, 'coefficient': sqrt(Rational(350,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(224,1)), 's': 3},
                                {'c': 4, 'coefficient': sqrt(Rational(350,1)), 's': 5}
                            ]
                        },
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(126,1)), 's': 4}]}
                    ],
                    [
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(84,1)), 's': 6}]},
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(336,1)), 's': 5},
                                {'c': 2, 'coefficient': -sqrt(Rational(84,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(525,1)), 's': 4},
                                {'c': 3, 'coefficient': -sqrt(Rational(756,1)), 's': 6},
                                {'c': 1, 'coefficient': sqrt(Rational(21,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(20,1), 's': 3},
                                {'c': 4, 'coefficient': Rational(-45,1), 's': 5},
                                {'c': 2, 'coefficient': Rational(18,1), 's': 7},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(150,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(2400,1)), 's': 4},
                                {'c': 3, 'coefficient': sqrt(Rational(1350,1)), 's': 6},
                                {'c': 1, 'coefficient': -sqrt(Rational(24,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(24,1)), 's': 1},
                                {'c': 6, 'coefficient': -sqrt(Rational(1350,1)), 's': 3},
                                {'c': 4, 'coefficient': sqrt(Rational(2400,1)), 's': 5},
                                {'c': 2, 'coefficient': -sqrt(Rational(150,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 7, 'coefficient': Rational(-18,1), 's': 2},
                                {'c': 5, 'coefficient': Rational(45,1), 's': 4},
                                {'c': 3, 'coefficient': Rational(-20,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(21,1)), 's': 1},
                                {'c': 6, 'coefficient': sqrt(Rational(756,1)), 's': 3},
                                {'c': 4, 'coefficient': -sqrt(Rational(525,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(84,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(336,1)), 's': 4}
                            ]
                        },
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(84,1)), 's': 3}]}
                    ],
                    [
                        {'terms': [{'c': 2, 'coefficient': Rational(6,1), 's': 7}]},
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(14,1), 's': 6},
                                {'c': 1, 'coefficient': Rational(-4,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(21,1), 's': 5},
                                {'c': 2, 'coefficient': Rational(-14,1), 's': 7},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(525,1)), 's': 4},
                                {'c': 3, 'coefficient': -sqrt(Rational(756,1)), 's': 6},
                                {'c': 1, 'coefficient': sqrt(Rational(21,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(350,1)), 's': 3},
                                {'c': 4, 'coefficient': -sqrt(Rational(1400,1)), 's': 5},
                                {'c': 2, 'coefficient': sqrt(Rational(126,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(126,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(1400,1)), 's': 4},
                                {'c': 3, 'coefficient': sqrt(Rational(350,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(21,1)), 's': 1},
                                {'c': 6, 'coefficient': -sqrt(Rational(756,1)), 's': 3},
                                {'c': 4, 'coefficient': sqrt(Rational(525,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 7, 'coefficient': Rational(-14,1), 's': 2},
                                {'c': 5, 'coefficient': Rational(21,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(-4,1), 's': 1},
                                {'c': 6, 'coefficient': Rational(14,1), 's': 3}
                            ]
                        },
                        {'terms': [{'c': 7, 'coefficient': Rational(6,1), 's': 2}]}
                    ],
                    [
                        {'terms': [{'c': 1, 'coefficient': Rational(3,1), 's': 8}]},
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(8,1), 's': 7},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(14,1), 's': 6},
                                {'c': 1, 'coefficient': Rational(-4,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(336,1)), 's': 5},
                                {'c': 2, 'coefficient': -sqrt(Rational(84,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(350,1)), 's': 4},
                                {'c': 3, 'coefficient': -sqrt(Rational(224,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(224,1)), 's': 3},
                                {'c': 4, 'coefficient': -sqrt(Rational(350,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(84,1)), 's': 2},
                                {'c': 5, 'coefficient': -sqrt(Rational(336,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(4,1), 's': 1},
                                {'c': 6, 'coefficient': Rational(-14,1), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 7, 'coefficient': Rational(-8,1), 's': 2}
                            ]
                        },
                        {'terms': [{'c': 8, 'coefficient': Rational(-3,1), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 9}]},
                        {'terms': [{'c': 1, 'coefficient': Rational(3,1), 's': 8}]},
                        {'terms': [{'c': 2, 'coefficient': Rational(6,1), 's': 7}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(84,1)), 's': 6}]},
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(126,1)), 's': 5}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(126,1)), 's': 4}]},
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(84,1)), 's': 3}]},
                        {'terms': [{'c': 7, 'coefficient': Rational(6,1), 's': 2}]},
                        {'terms': [{'c': 8, 'coefficient': Rational(3,1), 's': 1}]},
                        {'terms': [{'c': 9, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 9
            },
            {
                'entries': [
                    [
                        {'terms': [{'c': 11, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(11,1)), 's': 1}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(55,1)), 's': 2}]},
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(165,1)), 's': 3}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(330,1)), 's': 4}]},
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(462,1)), 's': 5}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(462,1)), 's': 6}]},
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(330,1)), 's': 7}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(165,1)), 's': 8}]},
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(55,1)), 's': 9}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(11,1)), 's': 10}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 11}]}
                    ],
                    [
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(11,1)), 's': 1}]},
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-10,1), 's': 2}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(20,1)), 's': 1},
                                {'c': 8, 'coefficient': sqrt(Rational(405,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(135,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(960,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(480,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(1470,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(1050,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(1512,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(1512,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(1050,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(1470,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(480,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(960,1)), 's': 7},
                                {'c': 2, 'coefficient': sqrt(Rational(135,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(405,1)), 's': 8},
                                {'c': 1, 'coefficient': -sqrt(Rational(20,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(-10,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 11}
                            ]
                        },
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(11,1)), 's': 10}]}
                    ],
                    [
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(55,1)), 's': 2}]},
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(20,1)), 's': 1},
                                {'c': 8, 'coefficient': -sqrt(Rational(405,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-18,1), 's': 2},
                                {'c': 7, 'coefficient': Rational(36,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(27,1)), 's': 1},
                                {'c': 8, 'coefficient': sqrt(Rational(1728,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(2352,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(216,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(4704,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(2646,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(840,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(7560,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(1890,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(1890,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(7560,1)), 's': 6},
                                {'c': 3, 'coefficient': sqrt(Rational(840,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(2646,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(4704,1)), 's': 7},
                                {'c': 2, 'coefficient': -sqrt(Rational(216,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(2352,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(1728,1)), 's': 8},
                                {'c': 1, 'coefficient': sqrt(Rational(27,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(-36,1), 's': 7},
                                {'c': 2, 'coefficient': Rational(18,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(405,1)), 's': 8},
                                {'c': 1, 'coefficient': -sqrt(Rational(20,1)), 's': 10}
                            ]
                        },
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(55,1)), 's': 9}]}
                    ],
                    [
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(165,1)), 's': 3}]},
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(135,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(960,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(27,1)), 's': 1},
                                {'c': 8, 'coefficient': -sqrt(Rational(1728,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(2352,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-24,1), 's': 2},
                                {'c': 7, 'coefficient': Rational(84,1), 's': 4},
                                {'c': 5, 'coefficient': Rational(-56,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(32,1)), 's': 1},
                                {'c': 8, 'coefficient': sqrt(Rational(3528,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(14112,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(2450,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(280,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(10080,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(15750,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(1120,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(1120,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(15750,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(10080,1)), 's': 7},
                                {'c': 2, 'coefficient': sqrt(Rational(280,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(2450,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(14112,1)), 's': 6},
                                {'c': 3, 'coefficient': sqrt(Rational(3528,1)), 's': 8},
                                {'c': 1, 'coefficient': -sqrt(Rational(32,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(-56,1), 's': 5},
                                {'c': 4, 'coefficient': Rational(84,1), 's': 7},
                                {'c': 2, 'coefficient': Rational(-24,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(2352,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(1728,1)), 's': 8},
                                {'c': 1, 'coefficient': sqrt(Rational(27,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(960,1)), 's': 7},
                                {'c': 2, 'coefficient': sqrt(Rational(135,1)), 's': 9}
                            ]
                        },
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(165,1)), 's': 8}]}
                    ],
                    [
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(330,1)), 's': 4}]},
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(480,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(1470,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(216,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(4704,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(2646,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(32,1)), 's': 1},
                                {'c': 8, 'coefficient': -sqrt(Rational(3528,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(14112,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(2450,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-28,1), 's': 2},
                                {'c': 7, 'coefficient': Rational(126,1), 's': 4},
                                {'c': 5, 'coefficient': Rational(-140,1), 's': 6},
                                {'c': 3, 'coefficient': Rational(35,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(35,1)), 's': 1},
                                {'c': 8, 'coefficient': sqrt(Rational(5040,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(31500,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(14000,1)), 's': 7},
                                {'c': 2, 'coefficient': -sqrt(Rational(315,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(315,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(14000,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(31500,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(5040,1)), 's': 8},
                                {'c': 1, 'coefficient': sqrt(Rational(35,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(-35,1), 's': 3},
                                {'c': 6, 'coefficient': Rational(140,1), 's': 5},
                                {'c': 4, 'coefficient': Rational(-126,1), 's': 7},
                                {'c': 2, 'coefficient': Rational(28,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(2450,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(14112,1)), 's': 6},
                                {'c': 3, 'coefficient': sqrt(Rational(3528,1)), 's': 8},
                                {'c': 1, 'coefficient': -sqrt(Rational(32,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(2646,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(4704,1)), 's': 7},
                                {'c': 2, 'coefficient': -sqrt(Rational(216,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(1470,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(480,1)), 's': 8}
                            ]
                        },
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(330,1)), 's': 7}]}
                    ],
                    [
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(462,1)), 's': 5}]},
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(1050,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(1512,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(840,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(7560,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(1890,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(280,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(10080,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(15750,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(1120,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(35,1)), 's': 1},
                                {'c': 8, 'coefficient': -sqrt(Rational(5040,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(31500,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(14000,1)), 's': 7},
                                {'c': 2, 'coefficient': sqrt(Rational(315,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-30,1), 's': 2},
                                {'c': 7, 'coefficient': Rational(150,1), 's': 4},
                                {'c': 5, 'coefficient': Rational(-200,1), 's': 6},
                                {'c': 3, 'coefficient': Rational(75,1), 's': 8},
                                {'c': 1, 'coefficient': Rational(-6,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(-6,1), 's': 1},
                                {'c': 8, 'coefficient': Rational(75,1), 's': 3},
                                {'c': 6, 'coefficient': Rational(-200,1), 's': 5},
                                {'c': 4, 'coefficient': Rational(150,1), 's': 7},
                                {'c': 2, 'coefficient': Rational(-30,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(315,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(14000,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(31500,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(5040,1)), 's': 8},
                                {'c': 1, 'coefficient': sqrt(Rational(35,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(1120,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(15750,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(10080,1)), 's': 7},
                                {'c': 2, 'coefficient': sqrt(Rational(280,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(1890,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(7560,1)), 's': 6},
                                {'c': 3, 'coefficient': sqrt(Rational(840,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(1512,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(1050,1)), 's': 7}
                            ]
                        },
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(462,1)), 's': 6}]}
                    ],
                    [
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(462,1)), 's': 6}]},
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(1512,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(1050,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(1890,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(7560,1)), 's': 6},
                                {'c': 3, 'coefficient': sqrt(Rational(840,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(1120,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(15750,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(10080,1)), 's': 7},
                                {'c': 2, 'coefficient': -sqrt(Rational(280,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(315,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(14000,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(31500,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(5040,1)), 's': 8},
                                {'c': 1, 'coefficient': sqrt(Rational(35,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(6,1), 's': 1},
                                {'c': 8, 'coefficient': Rational(-75,1), 's': 3},
                                {'c': 6, 'coefficient': Rational(200,1), 's': 5},
                                {'c': 4, 'coefficient': Rational(-150,1), 's': 7},
                                {'c': 2, 'coefficient': Rational(30,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-30,1), 's': 2},
                                {'c': 7, 'coefficient': Rational(150,1), 's': 4},
                                {'c': 5, 'coefficient': Rational(-200,1), 's': 6},
                                {'c': 3, 'coefficient': Rational(75,1), 's': 8},
                                {'c': 1, 'coefficient': Rational(-6,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(35,1)), 's': 1},
                                {'c': 8, 'coefficient': sqrt(Rational(5040,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(31500,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(14000,1)), 's': 7},
                                {'c': 2, 'coefficient': -sqrt(Rational(315,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(280,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(10080,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(15750,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(1120,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(840,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(7560,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(1890,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(1050,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(1512,1)), 's': 6}
                            ]
                        },
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(462,1)), 's': 5}]}
                    ],
                    [
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(330,1)), 's': 7}]},
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(1470,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(480,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(2646,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(4704,1)), 's': 7},
                                {'c': 2, 'coefficient': sqrt(Rational(216,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(2450,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(14112,1)), 's': 6},
                                {'c': 3, 'coefficient': sqrt(Rational(3528,1)), 's': 8},
                                {'c': 1, 'coefficient': -sqrt(Rational(32,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(35,1), 's': 3},
                                {'c': 6, 'coefficient': Rational(-140,1), 's': 5},
                                {'c': 4, 'coefficient': Rational(126,1), 's': 7},
                                {'c': 2, 'coefficient': Rational(-28,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(315,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(14000,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(31500,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(5040,1)), 's': 8},
                                {'c': 1, 'coefficient': sqrt(Rational(35,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(35,1)), 's': 1},
                                {'c': 8, 'coefficient': -sqrt(Rational(5040,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(31500,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(14000,1)), 's': 7},
                                {'c': 2, 'coefficient': sqrt(Rational(315,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-28,1), 's': 2},
                                {'c': 7, 'coefficient': Rational(126,1), 's': 4},
                                {'c': 5, 'coefficient': Rational(-140,1), 's': 6},
                                {'c': 3, 'coefficient': Rational(35,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(32,1)), 's': 1},
                                {'c': 8, 'coefficient': sqrt(Rational(3528,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(14112,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(2450,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(216,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(4704,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(2646,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(480,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(1470,1)), 's': 5}
                            ]
                        },
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(330,1)), 's': 4}]}
                    ],
                    [
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(165,1)), 's': 8}]},
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(960,1)), 's': 7},
                                {'c': 2, 'coefficient': -sqrt(Rational(135,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(2352,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(1728,1)), 's': 8},
                                {'c': 1, 'coefficient': sqrt(Rational(27,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(56,1), 's': 5},
                                {'c': 4, 'coefficient': Rational(-84,1), 's': 7},
                                {'c': 2, 'coefficient': Rational(24,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(2450,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(14112,1)), 's': 6},
                                {'c': 3, 'coefficient': sqrt(Rational(3528,1)), 's': 8},
                                {'c': 1, 'coefficient': -sqrt(Rational(32,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(1120,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(15750,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(10080,1)), 's': 7},
                                {'c': 2, 'coefficient': -sqrt(Rational(280,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(280,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(10080,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(15750,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(1120,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(32,1)), 's': 1},
                                {'c': 8, 'coefficient': -sqrt(Rational(3528,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(14112,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(2450,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-24,1), 's': 2},
                                {'c': 7, 'coefficient': Rational(84,1), 's': 4},
                                {'c': 5, 'coefficient': Rational(-56,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(27,1)), 's': 1},
                                {'c': 8, 'coefficient': sqrt(Rational(1728,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(2352,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(135,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(960,1)), 's': 4}
                            ]
                        },
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(165,1)), 's': 3}]}
                    ],
                    [
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(55,1)), 's': 9}]},
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(405,1)), 's': 8},
                                {'c': 1, 'coefficient': -sqrt(Rational(20,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(36,1), 's': 7},
                                {'c': 2, 'coefficient': Rational(-18,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(2352,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(1728,1)), 's': 8},
                                {'c': 1, 'coefficient': sqrt(Rational(27,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(2646,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(4704,1)), 's': 7},
                                {'c': 2, 'coefficient': sqrt(Rational(216,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(1890,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(7560,1)), 's': 6},
                                {'c': 3, 'coefficient': sqrt(Rational(840,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(840,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(7560,1)), 's': 5},
                                {'c': 4, 'coefficient': sqrt(Rational(1890,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(216,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(4704,1)), 's': 4},
                                {'c': 5, 'coefficient': sqrt(Rational(2646,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(27,1)), 's': 1},
                                {'c': 8, 'coefficient': -sqrt(Rational(1728,1)), 's': 3},
                                {'c': 6, 'coefficient': sqrt(Rational(2352,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-18,1), 's': 2},
                                {'c': 7, 'coefficient': Rational(36,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(20,1)), 's': 1},
                                {'c': 8, 'coefficient': sqrt(Rational(405,1)), 's': 3}
                            ]
                        },
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(55,1)), 's': 2}]}
                    ],
                    [
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(11,1)), 's': 10}]},
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(10,1), 's': 9},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(405,1)), 's': 8},
                                {'c': 1, 'coefficient': -sqrt(Rational(20,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(960,1)), 's': 7},
                                {'c': 2, 'coefficient': -sqrt(Rational(135,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(1470,1)), 's': 6},
                                {'c': 3, 'coefficient': -sqrt(Rational(480,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(1512,1)), 's': 5},
                                {'c': 4, 'coefficient': -sqrt(Rational(1050,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(1050,1)), 's': 4},
                                {'c': 5, 'coefficient': -sqrt(Rational(1512,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(480,1)), 's': 3},
                                {'c': 6, 'coefficient': -sqrt(Rational(1470,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(135,1)), 's': 2},
                                {'c': 7, 'coefficient': -sqrt(Rational(960,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(20,1)), 's': 1},
                                {'c': 8, 'coefficient': -sqrt(Rational(405,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 9, 'coefficient': Rational(-10,1), 's': 2}
                            ]
                        },
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(11,1)), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 11}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(11,1)), 's': 10}]},
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(55,1)), 's': 9}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(165,1)), 's': 8}]},
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(330,1)), 's': 7}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(462,1)), 's': 6}]},
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(462,1)), 's': 5}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(330,1)), 's': 4}]},
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(165,1)), 's': 3}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(55,1)), 's': 2}]},
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(11,1)), 's': 1}]},
                        {'terms': [{'c': 11, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 11
            },
            {
                'entries': [
                    [
                        {'terms': [{'c': 13, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 12, 'coefficient': -sqrt(Rational(13,1)), 's': 1}]},
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(78,1)), 's': 2}]},
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(286,1)), 's': 3}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(715,1)), 's': 4}]},
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(1287,1)), 's': 5}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(1716,1)), 's': 6}]},
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(1716,1)), 's': 7}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(1287,1)), 's': 8}]},
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(715,1)), 's': 9}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(286,1)), 's': 10}]},
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(78,1)), 's': 11}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(13,1)), 's': 12}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 13}]}
                    ],
                    [
                        {'terms': [{'c': 12, 'coefficient': sqrt(Rational(13,1)), 's': 1}]},
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-12,1), 's': 2}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(24,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(726,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(198,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(2200,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(880,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(4455,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(2475,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(6336,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(4752,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(6468,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(6468,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(4752,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(6336,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(2475,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(4455,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(880,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(2200,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(198,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(726,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(24,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(-12,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 13}
                            ]
                        },
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(13,1)), 's': 12}]}
                    ],
                    [
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(78,1)), 's': 2}]},
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(24,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(726,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-22,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(55,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(33,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(3300,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(7425,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(330,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(11880,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(11880,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(1650,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(26400,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(12936,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(4950,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(38808,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(9702,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(9702,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(38808,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(4950,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(12936,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(26400,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(1650,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(11880,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(11880,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(330,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(7425,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(3300,1)), 's': 10},
                                {'c': 1, 'coefficient': sqrt(Rational(33,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(-55,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(22,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(726,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(24,1)), 's': 12}
                            ]
                        },
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(78,1)), 's': 11}]}
                    ],
                    [
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(286,1)), 's': 3}]},
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(198,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(2200,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(33,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(3300,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(7425,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-30,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(135,1), 's': 4},
                                {'c': 7, 'coefficient': Rational(-120,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(40,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(7290,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(51840,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(17640,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(450,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(28800,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(88200,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(14112,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(2400,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(66150,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(95256,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(7350,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(7350,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(95256,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(66150,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(2400,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(14112,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(88200,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(28800,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(450,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(17640,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(51840,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(7290,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(40,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(-120,1), 's': 7},
                                {'c': 4, 'coefficient': Rational(135,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(-30,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(7425,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(3300,1)), 's': 10},
                                {'c': 1, 'coefficient': sqrt(Rational(33,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(2200,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(198,1)), 's': 11}
                            ]
                        },
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(286,1)), 's': 10}]}
                    ],
                    [
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(715,1)), 's': 4}]},
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(880,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(4455,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(330,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(11880,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(11880,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(40,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(7290,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(51840,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(17640,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-36,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(216,1), 's': 4},
                                {'c': 7, 'coefficient': Rational(-336,1), 's': 6},
                                {'c': 5, 'coefficient': Rational(126,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(45,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(11520,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(141120,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(141120,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(8820,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(540,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(47040,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(238140,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(105840,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(2940,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(2940,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(105840,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(238140,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(47040,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(540,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(8820,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(141120,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(141120,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(11520,1)), 's': 10},
                                {'c': 1, 'coefficient': sqrt(Rational(45,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(-126,1), 's': 5},
                                {'c': 6, 'coefficient': Rational(336,1), 's': 7},
                                {'c': 4, 'coefficient': Rational(-216,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(36,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(17640,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(51840,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(7290,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(40,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(11880,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(11880,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(330,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(4455,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(880,1)), 's': 10}
                            ]
                        },
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(715,1)), 's': 9}]}
                    ],
                    [
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(1287,1)), 's': 5}]},
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(2475,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(6336,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(1650,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(26400,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(12936,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(450,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(28800,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(88200,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(14112,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(45,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(11520,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(141120,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(141120,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(8820,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-40,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(280,1), 's': 4},
                                {'c': 7, 'coefficient': Rational(-560,1), 's': 6},
                                {'c': 5, 'coefficient': Rational(350,1), 's': 8},
                                {'c': 3, 'coefficient': Rational(-56,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(48,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(14700,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(235200,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(367500,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(58800,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(588,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(588,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(58800,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(367500,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(235200,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(14700,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(48,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(-56,1), 's': 3},
                                {'c': 8, 'coefficient': Rational(350,1), 's': 5},
                                {'c': 6, 'coefficient': Rational(-560,1), 's': 7},
                                {'c': 4, 'coefficient': Rational(280,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(-40,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(8820,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(141120,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(141120,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(11520,1)), 's': 10},
                                {'c': 1, 'coefficient': sqrt(Rational(45,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(14112,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(88200,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(28800,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(450,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(12936,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(26400,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(1650,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(6336,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(2475,1)), 's': 9}
                            ]
                        },
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(1287,1)), 's': 8}]}
                    ],
                    [
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(1716,1)), 's': 6}]},
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(4752,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(6468,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(4950,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(38808,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(9702,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(2400,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(66150,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(95256,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(7350,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(540,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(47040,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(238140,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(105840,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(2940,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(48,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(14700,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(235200,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(367500,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(58800,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(588,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-42,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(315,1), 's': 4},
                                {'c': 7, 'coefficient': Rational(-700,1), 's': 6},
                                {'c': 5, 'coefficient': Rational(525,1), 's': 8},
                                {'c': 3, 'coefficient': Rational(-126,1), 's': 10},
                                {'c': 1, 'coefficient': Rational(7,1), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': Rational(-7,1), 's': 1},
                                {'c': 10, 'coefficient': Rational(126,1), 's': 3},
                                {'c': 8, 'coefficient': Rational(-525,1), 's': 5},
                                {'c': 6, 'coefficient': Rational(700,1), 's': 7},
                                {'c': 4, 'coefficient': Rational(-315,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(42,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(588,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(58800,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(367500,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(235200,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(14700,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(48,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(2940,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(105840,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(238140,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(47040,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(540,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(7350,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(95256,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(66150,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(2400,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(9702,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(38808,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(4950,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(6468,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(4752,1)), 's': 8}
                            ]
                        },
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(1716,1)), 's': 7}]}
                    ],
                    [
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(1716,1)), 's': 7}]},
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(6468,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(4752,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(9702,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(38808,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(4950,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(7350,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(95256,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(66150,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(2400,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(2940,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(105840,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(238140,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(47040,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(540,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(588,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(58800,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(367500,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(235200,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(14700,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(48,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': Rational(7,1), 's': 1},
                                {'c': 10, 'coefficient': Rational(-126,1), 's': 3},
                                {'c': 8, 'coefficient': Rational(525,1), 's': 5},
                                {'c': 6, 'coefficient': Rational(-700,1), 's': 7},
                                {'c': 4, 'coefficient': Rational(315,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(-42,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-42,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(315,1), 's': 4},
                                {'c': 7, 'coefficient': Rational(-700,1), 's': 6},
                                {'c': 5, 'coefficient': Rational(525,1), 's': 8},
                                {'c': 3, 'coefficient': Rational(-126,1), 's': 10},
                                {'c': 1, 'coefficient': Rational(7,1), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(48,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(14700,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(235200,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(367500,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(58800,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(588,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(540,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(47040,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(238140,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(105840,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(2940,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(2400,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(66150,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(95256,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(7350,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(4950,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(38808,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(9702,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(4752,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(6468,1)), 's': 7}
                            ]
                        },
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(1716,1)), 's': 6}]}
                    ],
                    [
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(1287,1)), 's': 8}]},
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(6336,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(2475,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(12936,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(26400,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(1650,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(14112,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(88200,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(28800,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(450,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(8820,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(141120,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(141120,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(11520,1)), 's': 10},
                                {'c': 1, 'coefficient': sqrt(Rational(45,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(56,1), 's': 3},
                                {'c': 8, 'coefficient': Rational(-350,1), 's': 5},
                                {'c': 6, 'coefficient': Rational(560,1), 's': 7},
                                {'c': 4, 'coefficient': Rational(-280,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(40,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(588,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(58800,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(367500,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(235200,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(14700,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(48,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(48,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(14700,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(235200,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(367500,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(58800,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(588,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-40,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(280,1), 's': 4},
                                {'c': 7, 'coefficient': Rational(-560,1), 's': 6},
                                {'c': 5, 'coefficient': Rational(350,1), 's': 8},
                                {'c': 3, 'coefficient': Rational(-56,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(45,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(11520,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(141120,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(141120,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(8820,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(450,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(28800,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(88200,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(14112,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(1650,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(26400,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(12936,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(2475,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(6336,1)), 's': 6}
                            ]
                        },
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(1287,1)), 's': 5}]}
                    ],
                    [
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(715,1)), 's': 9}]},
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(4455,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(880,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(11880,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(11880,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(330,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(17640,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(51840,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(7290,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(40,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(126,1), 's': 5},
                                {'c': 6, 'coefficient': Rational(-336,1), 's': 7},
                                {'c': 4, 'coefficient': Rational(216,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(-36,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(8820,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(141120,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(141120,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(11520,1)), 's': 10},
                                {'c': 1, 'coefficient': sqrt(Rational(45,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(2940,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(105840,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(238140,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(47040,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(540,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(540,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(47040,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(238140,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(105840,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(2940,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(45,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(11520,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(141120,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(141120,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(8820,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-36,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(216,1), 's': 4},
                                {'c': 7, 'coefficient': Rational(-336,1), 's': 6},
                                {'c': 5, 'coefficient': Rational(126,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(40,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(7290,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(51840,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(17640,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(330,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(11880,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(11880,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(880,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(4455,1)), 's': 5}
                            ]
                        },
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(715,1)), 's': 4}]}
                    ],
                    [
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(286,1)), 's': 10}]},
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(2200,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(198,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(7425,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(3300,1)), 's': 10},
                                {'c': 1, 'coefficient': sqrt(Rational(33,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(120,1), 's': 7},
                                {'c': 4, 'coefficient': Rational(-135,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(30,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(17640,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(51840,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(7290,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(40,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(14112,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(88200,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(28800,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(450,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(7350,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(95256,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(66150,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(2400,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(2400,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(66150,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(95256,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(7350,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(450,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(28800,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(88200,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(14112,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(40,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(7290,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(51840,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(17640,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-30,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(135,1), 's': 4},
                                {'c': 7, 'coefficient': Rational(-120,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(33,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(3300,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(7425,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(198,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(2200,1)), 's': 4}
                            ]
                        },
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(286,1)), 's': 3}]}
                    ],
                    [
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(78,1)), 's': 11}]},
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(726,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(24,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(55,1), 's': 9},
                                {'c': 2, 'coefficient': Rational(-22,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(7425,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(3300,1)), 's': 10},
                                {'c': 1, 'coefficient': sqrt(Rational(33,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(11880,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(11880,1)), 's': 9},
                                {'c': 2, 'coefficient': sqrt(Rational(330,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(12936,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(26400,1)), 's': 8},
                                {'c': 3, 'coefficient': sqrt(Rational(1650,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(9702,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(38808,1)), 's': 7},
                                {'c': 4, 'coefficient': sqrt(Rational(4950,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(4950,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(38808,1)), 's': 6},
                                {'c': 5, 'coefficient': sqrt(Rational(9702,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(1650,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(26400,1)), 's': 5},
                                {'c': 6, 'coefficient': sqrt(Rational(12936,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(330,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(11880,1)), 's': 4},
                                {'c': 7, 'coefficient': sqrt(Rational(11880,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(33,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(3300,1)), 's': 3},
                                {'c': 8, 'coefficient': sqrt(Rational(7425,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-22,1), 's': 2},
                                {'c': 9, 'coefficient': Rational(55,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(24,1)), 's': 1},
                                {'c': 10, 'coefficient': sqrt(Rational(726,1)), 's': 3}
                            ]
                        },
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(78,1)), 's': 2}]}
                    ],
                    [
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(13,1)), 's': 12}]},
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(12,1), 's': 11},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(726,1)), 's': 10},
                                {'c': 1, 'coefficient': -sqrt(Rational(24,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(2200,1)), 's': 9},
                                {'c': 2, 'coefficient': -sqrt(Rational(198,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(4455,1)), 's': 8},
                                {'c': 3, 'coefficient': -sqrt(Rational(880,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(6336,1)), 's': 7},
                                {'c': 4, 'coefficient': -sqrt(Rational(2475,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(6468,1)), 's': 6},
                                {'c': 5, 'coefficient': -sqrt(Rational(4752,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(4752,1)), 's': 5},
                                {'c': 6, 'coefficient': -sqrt(Rational(6468,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(2475,1)), 's': 4},
                                {'c': 7, 'coefficient': -sqrt(Rational(6336,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(880,1)), 's': 3},
                                {'c': 8, 'coefficient': -sqrt(Rational(4455,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(198,1)), 's': 2},
                                {'c': 9, 'coefficient': -sqrt(Rational(2200,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(24,1)), 's': 1},
                                {'c': 10, 'coefficient': -sqrt(Rational(726,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 11, 'coefficient': Rational(-12,1), 's': 2}
                            ]
                        },
                        {'terms': [{'c': 12, 'coefficient': -sqrt(Rational(13,1)), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 13}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(13,1)), 's': 12}]},
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(78,1)), 's': 11}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(286,1)), 's': 10}]},
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(715,1)), 's': 9}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(1287,1)), 's': 8}]},
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(1716,1)), 's': 7}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(1716,1)), 's': 6}]},
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(1287,1)), 's': 5}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(715,1)), 's': 4}]},
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(286,1)), 's': 3}]},
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(78,1)), 's': 2}]},
                        {'terms': [{'c': 12, 'coefficient': sqrt(Rational(13,1)), 's': 1}]},
                        {'terms': [{'c': 13, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 13
            },
            {
                'entries': [
                    [
                        {'terms': [{'c': 15, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 14, 'coefficient': -sqrt(Rational(15,1)), 's': 1}]},
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(105,1)), 's': 2}]},
                        {'terms': [{'c': 12, 'coefficient': -sqrt(Rational(455,1)), 's': 3}]},
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(1365,1)), 's': 4}]},
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(3003,1)), 's': 5}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(5005,1)), 's': 6}]},
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(6435,1)), 's': 7}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(6435,1)), 's': 8}]},
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(5005,1)), 's': 9}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(3003,1)), 's': 10}]},
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(1365,1)), 's': 11}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(455,1)), 's': 12}]},
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(105,1)), 's': 13}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(15,1)), 's': 14}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 15}]}
                    ],
                    [
                        {'terms': [{'c': 14, 'coefficient': sqrt(Rational(15,1)), 's': 1}]},
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-14,1), 's': 2}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(28,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(1183,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(273,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(4368,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(1456,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(11011,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(5005,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(20020,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(12012,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(27027,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(21021,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(27456,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(27456,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(21021,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(27027,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(12012,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(20020,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(5005,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(11011,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(1456,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(4368,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(273,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(1183,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(28,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(-14,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 15}
                            ]
                        },
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(15,1)), 's': 14}]}
                    ],
                    [
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(105,1)), 's': 2}]},
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(28,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(1183,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-26,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(78,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(39,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(5616,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(18876,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(468,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(25168,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(39325,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(2860,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(71500,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(57915,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(10725,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(138996,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(61776,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(27027,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(192192,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(48048,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(48048,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(192192,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(27027,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(61776,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(138996,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(10725,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(57915,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(71500,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(2860,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(39325,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(25168,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(468,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(18876,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(5616,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(39,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(-78,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(26,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(1183,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(28,1)), 's': 14}
                            ]
                        },
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(105,1)), 's': 13}]}
                    ],
                    [
                        {'terms': [{'c': 12, 'coefficient': sqrt(Rational(455,1)), 's': 3}]},
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(273,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(4368,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(39,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(5616,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(18876,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-36,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(198,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-220,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(48,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(13068,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(145200,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(81675,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(660,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(66000,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(334125,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(95040,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(4400,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(200475,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(513216,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(77616,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(17325,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(399168,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(543312,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(44352,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(44352,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(543312,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(399168,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(17325,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(77616,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(513216,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(200475,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(4400,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(95040,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(334125,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(66000,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(660,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(81675,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(145200,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(13068,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(48,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(-220,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(198,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(-36,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(18876,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(5616,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(39,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(4368,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(273,1)), 's': 13}
                            ]
                        },
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(455,1)), 's': 12}]}
                    ],
                    [
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(1365,1)), 's': 4}]},
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(1456,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(11011,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(468,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(25168,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(39325,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(48,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(13068,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(145200,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(81675,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-44,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(330,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-660,1), 's': 6},
                                {'c': 7, 'coefficient': Rational(330,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(55,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(22000,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(445500,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(792000,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(97020,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(825,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(118800,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(1069200,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(931392,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(58212,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(5775,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(369600,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(1629936,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(724416,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(23100,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(23100,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(724416,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(1629936,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(369600,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(5775,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(58212,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(931392,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(1069200,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(118800,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(825,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(97020,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(792000,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(445500,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(22000,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(55,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(-330,1), 's': 7},
                                {'c': 6, 'coefficient': Rational(660,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(-330,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(44,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(81675,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(145200,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(13068,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(48,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(39325,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(25168,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(468,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(11011,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(1456,1)), 's': 12}
                            ]
                        },
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(1365,1)), 's': 11}]}
                    ],
                    [
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(3003,1)), 's': 5}]},
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(5005,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(20020,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(2860,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(71500,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(57915,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(660,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(66000,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(334125,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(95040,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(55,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(22000,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(445500,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(792000,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(97020,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-50,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(450,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-1200,1), 's': 6},
                                {'c': 7, 'coefficient': Rational(1050,1), 's': 8},
                                {'c': 5, 'coefficient': Rational(-252,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(60,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(30375,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(864000,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(2646000,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(952560,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(26460,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(945,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(168000,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(2058000,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(2963520,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(514500,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(6720,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(6720,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(514500,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(2963520,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(2058000,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(168000,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(945,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(26460,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(952560,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(2646000,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(864000,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(30375,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(60,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(-252,1), 's': 5},
                                {'c': 8, 'coefficient': Rational(1050,1), 's': 7},
                                {'c': 6, 'coefficient': Rational(-1200,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(450,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(-50,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(97020,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(792000,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(445500,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(22000,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(55,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(95040,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(334125,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(66000,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(660,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(57915,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(71500,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(2860,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(20020,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(5005,1)), 's': 11}
                            ]
                        },
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(3003,1)), 's': 10}]}
                    ],
                    [
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(5005,1)), 's': 6}]},
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(12012,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(27027,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(10725,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(138996,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(61776,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(4400,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(200475,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(513216,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(77616,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(825,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(118800,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(1069200,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(931392,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(58212,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(60,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(30375,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(864000,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(2646000,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(952560,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(26460,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-54,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(540,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-1680,1), 's': 6},
                                {'c': 7, 'coefficient': Rational(1890,1), 's': 8},
                                {'c': 5, 'coefficient': Rational(-756,1), 's': 10},
                                {'c': 3, 'coefficient': Rational(84,1), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(63,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(36288,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(1234800,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(4939200,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(2778300,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(197568,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(1008,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1008,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(197568,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(2778300,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(4939200,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(1234800,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(36288,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(63,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': Rational(-84,1), 's': 3},
                                {'c': 10, 'coefficient': Rational(756,1), 's': 5},
                                {'c': 8, 'coefficient': Rational(-1890,1), 's': 7},
                                {'c': 6, 'coefficient': Rational(1680,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(-540,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(54,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(26460,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(952560,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(2646000,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(864000,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(30375,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(60,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(58212,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(931392,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(1069200,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(118800,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(825,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(77616,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(513216,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(200475,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(4400,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(61776,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(138996,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(10725,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(27027,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(12012,1)), 's': 10}
                            ]
                        },
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(5005,1)), 's': 9}]}
                    ],
                    [
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(6435,1)), 's': 7}]},
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(21021,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(27456,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(27027,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(192192,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(48048,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(17325,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(399168,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(543312,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(44352,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(5775,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(369600,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(1629936,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(724416,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(23100,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(945,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(168000,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(2058000,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(2963520,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(514500,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(6720,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(63,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(36288,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(1234800,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(4939200,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(2778300,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(197568,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(1008,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-56,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(588,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-1960,1), 's': 6},
                                {'c': 7, 'coefficient': Rational(2450,1), 's': 8},
                                {'c': 5, 'coefficient': Rational(-1176,1), 's': 10},
                                {'c': 3, 'coefficient': Rational(196,1), 's': 12},
                                {'c': 1, 'coefficient': Rational(-8,1), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': Rational(-8,1), 's': 1},
                                {'c': 12, 'coefficient': Rational(196,1), 's': 3},
                                {'c': 10, 'coefficient': Rational(-1176,1), 's': 5},
                                {'c': 8, 'coefficient': Rational(2450,1), 's': 7},
                                {'c': 6, 'coefficient': Rational(-1960,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(588,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(-56,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1008,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(197568,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(2778300,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(4939200,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(1234800,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(36288,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(63,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(6720,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(514500,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(2963520,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(2058000,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(168000,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(945,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(23100,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(724416,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(1629936,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(369600,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(5775,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(44352,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(543312,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(399168,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(17325,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(48048,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(192192,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(27027,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(27456,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(21021,1)), 's': 9}
                            ]
                        },
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(6435,1)), 's': 8}]}
                    ],
                    [
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(6435,1)), 's': 8}]},
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(27456,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(21021,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(48048,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(192192,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(27027,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(44352,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(543312,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(399168,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(17325,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(23100,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(724416,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(1629936,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(369600,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(5775,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(6720,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(514500,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(2963520,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(2058000,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(168000,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(945,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1008,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(197568,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(2778300,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(4939200,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(1234800,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(36288,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(63,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': Rational(8,1), 's': 1},
                                {'c': 12, 'coefficient': Rational(-196,1), 's': 3},
                                {'c': 10, 'coefficient': Rational(1176,1), 's': 5},
                                {'c': 8, 'coefficient': Rational(-2450,1), 's': 7},
                                {'c': 6, 'coefficient': Rational(1960,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(-588,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(56,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-56,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(588,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-1960,1), 's': 6},
                                {'c': 7, 'coefficient': Rational(2450,1), 's': 8},
                                {'c': 5, 'coefficient': Rational(-1176,1), 's': 10},
                                {'c': 3, 'coefficient': Rational(196,1), 's': 12},
                                {'c': 1, 'coefficient': Rational(-8,1), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(63,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(36288,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(1234800,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(4939200,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(2778300,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(197568,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(1008,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(945,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(168000,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(2058000,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(2963520,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(514500,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(6720,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(5775,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(369600,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(1629936,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(724416,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(23100,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(17325,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(399168,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(543312,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(44352,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(27027,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(192192,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(48048,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(21021,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(27456,1)), 's': 8}
                            ]
                        },
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(6435,1)), 's': 7}]}
                    ],
                    [
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(5005,1)), 's': 9}]},
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(27027,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(12012,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(61776,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(138996,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(10725,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(77616,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(513216,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(200475,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(4400,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(58212,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(931392,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(1069200,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(118800,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(825,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(26460,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(952560,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(2646000,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(864000,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(30375,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(60,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': Rational(84,1), 's': 3},
                                {'c': 10, 'coefficient': Rational(-756,1), 's': 5},
                                {'c': 8, 'coefficient': Rational(1890,1), 's': 7},
                                {'c': 6, 'coefficient': Rational(-1680,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(540,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(-54,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1008,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(197568,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(2778300,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(4939200,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(1234800,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(36288,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(63,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(63,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(36288,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(1234800,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(4939200,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(2778300,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(197568,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(1008,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-54,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(540,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-1680,1), 's': 6},
                                {'c': 7, 'coefficient': Rational(1890,1), 's': 8},
                                {'c': 5, 'coefficient': Rational(-756,1), 's': 10},
                                {'c': 3, 'coefficient': Rational(84,1), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(60,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(30375,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(864000,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(2646000,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(952560,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(26460,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(825,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(118800,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(1069200,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(931392,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(58212,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(4400,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(200475,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(513216,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(77616,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(10725,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(138996,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(61776,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(12012,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(27027,1)), 's': 7}
                            ]
                        },
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(5005,1)), 's': 6}]}
                    ],
                    [
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(3003,1)), 's': 10}]},
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(20020,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(5005,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(57915,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(71500,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(2860,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(95040,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(334125,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(66000,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(660,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(97020,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(792000,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(445500,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(22000,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(55,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(252,1), 's': 5},
                                {'c': 8, 'coefficient': Rational(-1050,1), 's': 7},
                                {'c': 6, 'coefficient': Rational(1200,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(-450,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(50,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(26460,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(952560,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(2646000,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(864000,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(30375,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(60,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(6720,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(514500,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(2963520,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(2058000,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(168000,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(945,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(945,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(168000,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(2058000,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(2963520,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(514500,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(6720,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(60,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(30375,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(864000,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(2646000,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(952560,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(26460,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-50,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(450,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-1200,1), 's': 6},
                                {'c': 7, 'coefficient': Rational(1050,1), 's': 8},
                                {'c': 5, 'coefficient': Rational(-252,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(55,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(22000,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(445500,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(792000,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(97020,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(660,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(66000,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(334125,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(95040,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(2860,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(71500,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(57915,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(5005,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(20020,1)), 's': 6}
                            ]
                        },
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(3003,1)), 's': 5}]}
                    ],
                    [
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(1365,1)), 's': 11}]},
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(11011,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(1456,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(39325,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(25168,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(468,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(81675,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(145200,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(13068,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(48,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(330,1), 's': 7},
                                {'c': 6, 'coefficient': Rational(-660,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(330,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(-44,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(97020,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(792000,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(445500,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(22000,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(55,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(58212,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(931392,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(1069200,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(118800,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(825,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(23100,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(724416,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(1629936,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(369600,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(5775,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(5775,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(369600,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(1629936,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(724416,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(23100,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(825,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(118800,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(1069200,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(931392,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(58212,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(55,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(22000,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(445500,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(792000,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(97020,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-44,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(330,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-660,1), 's': 6},
                                {'c': 7, 'coefficient': Rational(330,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(48,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(13068,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(145200,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(81675,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(468,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(25168,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(39325,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(1456,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(11011,1)), 's': 5}
                            ]
                        },
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(1365,1)), 's': 4}]}
                    ],
                    [
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(455,1)), 's': 12}]},
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(4368,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(273,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(18876,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(5616,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(39,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(220,1), 's': 9},
                                {'c': 4, 'coefficient': Rational(-198,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(36,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(81675,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(145200,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(13068,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(48,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(95040,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(334125,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(66000,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(660,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(77616,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(513216,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(200475,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(4400,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(44352,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(543312,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(399168,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(17325,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(17325,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(399168,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(543312,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(44352,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(4400,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(200475,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(513216,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(77616,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(660,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(66000,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(334125,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(95040,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(48,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(13068,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(145200,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(81675,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-36,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(198,1), 's': 4},
                                {'c': 9, 'coefficient': Rational(-220,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(39,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(5616,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(18876,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(273,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(4368,1)), 's': 4}
                            ]
                        },
                        {'terms': [{'c': 12, 'coefficient': -sqrt(Rational(455,1)), 's': 3}]}
                    ],
                    [
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(105,1)), 's': 13}]},
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(1183,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(28,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(78,1), 's': 11},
                                {'c': 2, 'coefficient': Rational(-26,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(18876,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(5616,1)), 's': 12},
                                {'c': 1, 'coefficient': sqrt(Rational(39,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(39325,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(25168,1)), 's': 11},
                                {'c': 2, 'coefficient': sqrt(Rational(468,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(57915,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(71500,1)), 's': 10},
                                {'c': 3, 'coefficient': sqrt(Rational(2860,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(61776,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(138996,1)), 's': 9},
                                {'c': 4, 'coefficient': sqrt(Rational(10725,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(48048,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(192192,1)), 's': 8},
                                {'c': 5, 'coefficient': sqrt(Rational(27027,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(27027,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(192192,1)), 's': 7},
                                {'c': 6, 'coefficient': sqrt(Rational(48048,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(10725,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(138996,1)), 's': 6},
                                {'c': 7, 'coefficient': sqrt(Rational(61776,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(2860,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(71500,1)), 's': 5},
                                {'c': 8, 'coefficient': sqrt(Rational(57915,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(468,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(25168,1)), 's': 4},
                                {'c': 9, 'coefficient': sqrt(Rational(39325,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(39,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(5616,1)), 's': 3},
                                {'c': 10, 'coefficient': sqrt(Rational(18876,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-26,1), 's': 2},
                                {'c': 11, 'coefficient': Rational(78,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(28,1)), 's': 1},
                                {'c': 12, 'coefficient': sqrt(Rational(1183,1)), 's': 3}
                            ]
                        },
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(105,1)), 's': 2}]}
                    ],
                    [
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(15,1)), 's': 14}]},
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(14,1), 's': 13},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(1183,1)), 's': 12},
                                {'c': 1, 'coefficient': -sqrt(Rational(28,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(4368,1)), 's': 11},
                                {'c': 2, 'coefficient': -sqrt(Rational(273,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(11011,1)), 's': 10},
                                {'c': 3, 'coefficient': -sqrt(Rational(1456,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(20020,1)), 's': 9},
                                {'c': 4, 'coefficient': -sqrt(Rational(5005,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(27027,1)), 's': 8},
                                {'c': 5, 'coefficient': -sqrt(Rational(12012,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(27456,1)), 's': 7},
                                {'c': 6, 'coefficient': -sqrt(Rational(21021,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(21021,1)), 's': 6},
                                {'c': 7, 'coefficient': -sqrt(Rational(27456,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(12012,1)), 's': 5},
                                {'c': 8, 'coefficient': -sqrt(Rational(27027,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(5005,1)), 's': 4},
                                {'c': 9, 'coefficient': -sqrt(Rational(20020,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(1456,1)), 's': 3},
                                {'c': 10, 'coefficient': -sqrt(Rational(11011,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(273,1)), 's': 2},
                                {'c': 11, 'coefficient': -sqrt(Rational(4368,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(28,1)), 's': 1},
                                {'c': 12, 'coefficient': -sqrt(Rational(1183,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 13, 'coefficient': Rational(-14,1), 's': 2}
                            ]
                        },
                        {'terms': [{'c': 14, 'coefficient': -sqrt(Rational(15,1)), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 15}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(15,1)), 's': 14}]},
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(105,1)), 's': 13}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(455,1)), 's': 12}]},
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(1365,1)), 's': 11}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(3003,1)), 's': 10}]},
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(5005,1)), 's': 9}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(6435,1)), 's': 8}]},
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(6435,1)), 's': 7}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(5005,1)), 's': 6}]},
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(3003,1)), 's': 5}]},
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(1365,1)), 's': 4}]},
                        {'terms': [{'c': 12, 'coefficient': sqrt(Rational(455,1)), 's': 3}]},
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(105,1)), 's': 2}]},
                        {'terms': [{'c': 14, 'coefficient': sqrt(Rational(15,1)), 's': 1}]},
                        {'terms': [{'c': 15, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 15
            },
            {
                'entries': [
                    [
                        {'terms': [{'c': 17, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 16, 'coefficient': -sqrt(Rational(17,1)), 's': 1}]},
                        {'terms': [{'c': 15, 'coefficient': sqrt(Rational(136,1)), 's': 2}]},
                        {'terms': [{'c': 14, 'coefficient': -sqrt(Rational(680,1)), 's': 3}]},
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(2380,1)), 's': 4}]},
                        {'terms': [{'c': 12, 'coefficient': -sqrt(Rational(6188,1)), 's': 5}]},
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(12376,1)), 's': 6}]},
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(19448,1)), 's': 7}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(24310,1)), 's': 8}]},
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(24310,1)), 's': 9}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(19448,1)), 's': 10}]},
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(12376,1)), 's': 11}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(6188,1)), 's': 12}]},
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(2380,1)), 's': 13}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(680,1)), 's': 14}]},
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(136,1)), 's': 15}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(17,1)), 's': 16}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 17}]}
                    ],
                    [
                        {'terms': [{'c': 16, 'coefficient': sqrt(Rational(17,1)), 's': 1}]},
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-16,1), 's': 2}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(32,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(1800,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(360,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(7840,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(2240,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(23660,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(9100,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(52416,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(26208,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(88088,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(56056,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(114400,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(91520,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(115830,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(115830,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(91520,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(114400,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(56056,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(88088,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(26208,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(52416,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(9100,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(23660,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(2240,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(7840,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(360,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(1800,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(32,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(-16,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 17}
                            ]
                        },
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(17,1)), 's': 16}]}
                    ],
                    [
                        {'terms': [{'c': 15, 'coefficient': sqrt(Rational(136,1)), 's': 2}]},
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(32,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(1800,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-30,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(105,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(45,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(8820,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(41405,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(630,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(47320,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(106470,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(4550,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(163800,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(198198,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(20475,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(396396,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(275275,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(63063,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(700700,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(289575,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(140140,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(926640,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(231660,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(231660,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(926640,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(140140,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(289575,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(700700,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(63063,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(275275,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(396396,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(20475,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(198198,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(163800,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(4550,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(106470,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(47320,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(630,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(41405,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(8820,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(45,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(-105,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(30,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(1800,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(32,1)), 's': 16}
                            ]
                        },
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(136,1)), 's': 15}]}
                    ],
                    [
                        {'terms': [{'c': 14, 'coefficient': sqrt(Rational(680,1)), 's': 3}]},
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(360,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(7840,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(45,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(8820,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(41405,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-42,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(273,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-364,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(56,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(21294,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(340704,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(286286,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(910,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(131040,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(990990,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(440440,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(7280,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(495495,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(1981980,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(495495,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(35035,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(1261260,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(2837835,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(411840,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(112112,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(2270268,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(2965248,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(252252,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(252252,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(2965248,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(2270268,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(112112,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(411840,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(2837835,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(1261260,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(35035,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(495495,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(1981980,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(495495,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(7280,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(440440,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(990990,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(131040,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(910,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(286286,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(340704,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(21294,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(56,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(-364,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(273,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(-42,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(41405,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(8820,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(45,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(7840,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(360,1)), 's': 15}
                            ]
                        },
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(680,1)), 's': 14}]}
                    ],
                    [
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(2380,1)), 's': 4}]},
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(2240,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(23660,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(630,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(47320,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(106470,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(56,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(21294,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(340704,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(286286,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-52,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(468,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-1144,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(715,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(65,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(37440,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(1132560,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(3146000,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(637065,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1170,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(251680,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(3539250,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(5096520,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(566280,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(10010,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(1001000,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(7297290,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(5765760,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(360360,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(50050,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(2594592,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(10378368,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(4612608,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(162162,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(162162,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(4612608,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(10378368,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(2594592,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(50050,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(360360,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(5765760,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(7297290,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(1001000,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(10010,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(566280,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(5096520,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(3539250,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(251680,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(1170,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(637065,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(3146000,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(1132560,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(37440,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(65,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(-715,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(1144,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(-468,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(52,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(286286,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(340704,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(21294,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(56,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(106470,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(47320,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(630,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(23660,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(2240,1)), 's': 14}
                            ]
                        },
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(2380,1)), 's': 13}]}
                    ],
                    [
                        {'terms': [{'c': 12, 'coefficient': sqrt(Rational(6188,1)), 's': 5}]},
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(9100,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(52416,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(4550,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(163800,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(198198,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(910,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(131040,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(990990,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(440440,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(65,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(37440,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(1132560,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(3146000,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(637065,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-60,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(660,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-2200,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(2475,1), 's': 8},
                                {'c': 7, 'coefficient': Rational(-792,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(72,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(54450,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(2420000,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(12251250,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(7840800,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(426888,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1386,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(385000,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(7796250,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(19958400,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(6791400,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(199584,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(12320,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(1559250,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(15966720,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(21732480,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(3991680,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(62370,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(62370,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(3991680,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(21732480,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(15966720,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(1559250,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(12320,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(199584,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(6791400,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(19958400,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(7796250,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(385000,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(1386,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(426888,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(7840800,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(12251250,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(2420000,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(54450,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(72,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(-792,1), 's': 7},
                                {'c': 8, 'coefficient': Rational(2475,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(-2200,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(660,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(-60,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(637065,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(3146000,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(1132560,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(37440,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(65,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(440440,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(990990,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(131040,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(910,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(198198,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(163800,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(4550,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(52416,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(9100,1)), 's': 13}
                            ]
                        },
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(6188,1)), 's': 12}]}
                    ],
                    [
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(12376,1)), 's': 6}]},
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(26208,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(88088,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(20475,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(396396,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(275275,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(7280,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(495495,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(1981980,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(495495,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1170,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(251680,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(3539250,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(5096520,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(566280,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(72,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(54450,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(2420000,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(12251250,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(7840800,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(426888,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-66,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(825,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-3300,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(4950,1), 's': 8},
                                {'c': 7, 'coefficient': Rational(-2772,1), 's': 10},
                                {'c': 5, 'coefficient': Rational(462,1), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(77,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(69300,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(3898125,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(27720000,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(30561300,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(4889808,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(69300,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1540,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(498960,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(12474000,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(43464960,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(24449040,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(1995840,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(13860,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(13860,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(1995840,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(24449040,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(43464960,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(12474000,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(498960,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(1540,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(69300,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(4889808,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(30561300,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(27720000,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(3898125,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(69300,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(77,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': Rational(-462,1), 's': 5},
                                {'c': 10, 'coefficient': Rational(2772,1), 's': 7},
                                {'c': 8, 'coefficient': Rational(-4950,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(3300,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(-825,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(66,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(426888,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(7840800,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(12251250,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(2420000,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(54450,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(72,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(566280,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(5096520,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(3539250,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(251680,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(1170,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(495495,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(1981980,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(495495,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(7280,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(275275,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(396396,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(20475,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(88088,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(26208,1)), 's': 12}
                            ]
                        },
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(12376,1)), 's': 11}]}
                    ],
                    [
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(19448,1)), 's': 7}]},
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(56056,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(114400,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(63063,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(700700,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(289575,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(35035,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(1261260,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(2837835,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(411840,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(10010,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(1001000,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(7297290,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(5765760,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(360360,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1386,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(385000,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(7796250,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(19958400,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(6791400,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(199584,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(77,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(69300,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(3898125,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(27720000,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(30561300,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(4889808,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(69300,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-70,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(945,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-4200,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(7350,1), 's': 8},
                                {'c': 7, 'coefficient': Rational(-5292,1), 's': 10},
                                {'c': 5, 'coefficient': Rational(1470,1), 's': 12},
                                {'c': 3, 'coefficient': Rational(-120,1), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(80,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(79380,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(5080320,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(43218000,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(62233920,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(15558480,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(564480,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(1620,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1620,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(564480,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(15558480,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(62233920,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(43218000,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(5080320,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(79380,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(80,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': Rational(-120,1), 's': 3},
                                {'c': 12, 'coefficient': Rational(1470,1), 's': 5},
                                {'c': 10, 'coefficient': Rational(-5292,1), 's': 7},
                                {'c': 8, 'coefficient': Rational(7350,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(-4200,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(945,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(-70,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(69300,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(4889808,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(30561300,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(27720000,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(3898125,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(69300,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(77,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(199584,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(6791400,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(19958400,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(7796250,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(385000,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(1386,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(360360,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(5765760,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(7297290,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(1001000,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(10010,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(411840,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(2837835,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(1261260,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(35035,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(289575,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(700700,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(63063,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(114400,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(56056,1)), 's': 11}
                            ]
                        },
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(19448,1)), 's': 10}]}
                    ],
                    [
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(24310,1)), 's': 8}]},
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(91520,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(115830,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(140140,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(926640,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(231660,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(112112,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(2270268,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(2965248,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(252252,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(50050,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(2594592,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(10378368,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(4612608,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(162162,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(12320,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(1559250,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(15966720,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(21732480,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(3991680,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(62370,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1540,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(498960,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(12474000,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(43464960,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(24449040,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(1995840,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(13860,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(80,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(79380,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(5080320,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(43218000,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(62233920,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(15558480,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(564480,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(1620,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-72,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(1008,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-4704,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(8820,1), 's': 8},
                                {'c': 7, 'coefficient': Rational(-7056,1), 's': 10},
                                {'c': 5, 'coefficient': Rational(2352,1), 's': 12},
                                {'c': 3, 'coefficient': Rational(-288,1), 's': 14},
                                {'c': 1, 'coefficient': Rational(9,1), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': Rational(-9,1), 's': 1},
                                {'c': 14, 'coefficient': Rational(288,1), 's': 3},
                                {'c': 12, 'coefficient': Rational(-2352,1), 's': 5},
                                {'c': 10, 'coefficient': Rational(7056,1), 's': 7},
                                {'c': 8, 'coefficient': Rational(-8820,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(4704,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(-1008,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(72,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1620,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(564480,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(15558480,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(62233920,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(43218000,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(5080320,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(79380,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(80,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(13860,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(1995840,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(24449040,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(43464960,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(12474000,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(498960,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(1540,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(62370,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(3991680,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(21732480,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(15966720,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(1559250,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(12320,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(162162,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(4612608,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(10378368,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(2594592,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(50050,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(252252,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(2965248,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(2270268,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(112112,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(231660,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(926640,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(140140,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(115830,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(91520,1)), 's': 10}
                            ]
                        },
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(24310,1)), 's': 9}]}
                    ],
                    [
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(24310,1)), 's': 9}]},
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(115830,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(91520,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(231660,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(926640,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(140140,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(252252,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(2965248,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(2270268,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(112112,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(162162,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(4612608,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(10378368,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(2594592,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(50050,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(62370,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(3991680,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(21732480,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(15966720,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(1559250,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(12320,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(13860,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(1995840,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(24449040,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(43464960,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(12474000,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(498960,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(1540,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1620,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(564480,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(15558480,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(62233920,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(43218000,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(5080320,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(79380,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(80,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': Rational(9,1), 's': 1},
                                {'c': 14, 'coefficient': Rational(-288,1), 's': 3},
                                {'c': 12, 'coefficient': Rational(2352,1), 's': 5},
                                {'c': 10, 'coefficient': Rational(-7056,1), 's': 7},
                                {'c': 8, 'coefficient': Rational(8820,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(-4704,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(1008,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(-72,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-72,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(1008,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-4704,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(8820,1), 's': 8},
                                {'c': 7, 'coefficient': Rational(-7056,1), 's': 10},
                                {'c': 5, 'coefficient': Rational(2352,1), 's': 12},
                                {'c': 3, 'coefficient': Rational(-288,1), 's': 14},
                                {'c': 1, 'coefficient': Rational(9,1), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(80,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(79380,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(5080320,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(43218000,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(62233920,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(15558480,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(564480,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(1620,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1540,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(498960,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(12474000,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(43464960,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(24449040,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(1995840,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(13860,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(12320,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(1559250,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(15966720,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(21732480,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(3991680,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(62370,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(50050,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(2594592,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(10378368,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(4612608,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(162162,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(112112,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(2270268,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(2965248,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(252252,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(140140,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(926640,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(231660,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(91520,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(115830,1)), 's': 9}
                            ]
                        },
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(24310,1)), 's': 8}]}
                    ],
                    [
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(19448,1)), 's': 10}]},
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(114400,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(56056,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(289575,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(700700,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(63063,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(411840,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(2837835,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(1261260,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(35035,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(360360,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(5765760,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(7297290,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(1001000,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(10010,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(199584,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(6791400,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(19958400,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(7796250,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(385000,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(1386,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(69300,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(4889808,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(30561300,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(27720000,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(3898125,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(69300,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(77,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': Rational(120,1), 's': 3},
                                {'c': 12, 'coefficient': Rational(-1470,1), 's': 5},
                                {'c': 10, 'coefficient': Rational(5292,1), 's': 7},
                                {'c': 8, 'coefficient': Rational(-7350,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(4200,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(-945,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(70,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1620,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(564480,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(15558480,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(62233920,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(43218000,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(5080320,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(79380,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(80,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(80,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(79380,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(5080320,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(43218000,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(62233920,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(15558480,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(564480,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(1620,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-70,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(945,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-4200,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(7350,1), 's': 8},
                                {'c': 7, 'coefficient': Rational(-5292,1), 's': 10},
                                {'c': 5, 'coefficient': Rational(1470,1), 's': 12},
                                {'c': 3, 'coefficient': Rational(-120,1), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(77,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(69300,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(3898125,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(27720000,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(30561300,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(4889808,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(69300,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1386,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(385000,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(7796250,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(19958400,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(6791400,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(199584,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(10010,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(1001000,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(7297290,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(5765760,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(360360,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(35035,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(1261260,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(2837835,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(411840,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(63063,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(700700,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(289575,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(56056,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(114400,1)), 's': 8}
                            ]
                        },
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(19448,1)), 's': 7}]}
                    ],
                    [
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(12376,1)), 's': 11}]},
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(88088,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(26208,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(275275,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(396396,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(20475,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(495495,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(1981980,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(495495,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(7280,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(566280,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(5096520,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(3539250,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(251680,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(1170,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(426888,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(7840800,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(12251250,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(2420000,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(54450,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(72,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': Rational(462,1), 's': 5},
                                {'c': 10, 'coefficient': Rational(-2772,1), 's': 7},
                                {'c': 8, 'coefficient': Rational(4950,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(-3300,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(825,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(-66,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(69300,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(4889808,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(30561300,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(27720000,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(3898125,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(69300,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(77,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(13860,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(1995840,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(24449040,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(43464960,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(12474000,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(498960,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(1540,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1540,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(498960,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(12474000,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(43464960,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(24449040,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(1995840,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(13860,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(77,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(69300,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(3898125,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(27720000,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(30561300,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(4889808,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(69300,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-66,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(825,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-3300,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(4950,1), 's': 8},
                                {'c': 7, 'coefficient': Rational(-2772,1), 's': 10},
                                {'c': 5, 'coefficient': Rational(462,1), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(72,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(54450,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(2420000,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(12251250,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(7840800,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(426888,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1170,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(251680,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(3539250,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(5096520,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(566280,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(7280,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(495495,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(1981980,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(495495,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(20475,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(396396,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(275275,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(26208,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(88088,1)), 's': 7}
                            ]
                        },
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(12376,1)), 's': 6}]}
                    ],
                    [
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(6188,1)), 's': 12}]},
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(52416,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(9100,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(198198,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(163800,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(4550,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(440440,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(990990,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(131040,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(910,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(637065,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(3146000,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(1132560,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(37440,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(65,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(792,1), 's': 7},
                                {'c': 8, 'coefficient': Rational(-2475,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(2200,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(-660,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(60,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(426888,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(7840800,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(12251250,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(2420000,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(54450,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(72,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(199584,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(6791400,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(19958400,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(7796250,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(385000,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(1386,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(62370,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(3991680,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(21732480,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(15966720,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(1559250,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(12320,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(12320,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(1559250,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(15966720,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(21732480,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(3991680,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(62370,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1386,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(385000,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(7796250,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(19958400,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(6791400,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(199584,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(72,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(54450,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(2420000,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(12251250,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(7840800,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(426888,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-60,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(660,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-2200,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(2475,1), 's': 8},
                                {'c': 7, 'coefficient': Rational(-792,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(65,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(37440,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(1132560,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(3146000,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(637065,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(910,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(131040,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(990990,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(440440,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(4550,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(163800,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(198198,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(9100,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(52416,1)), 's': 6}
                            ]
                        },
                        {'terms': [{'c': 12, 'coefficient': -sqrt(Rational(6188,1)), 's': 5}]}
                    ],
                    [
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(2380,1)), 's': 13}]},
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(23660,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(2240,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(106470,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(47320,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(630,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(286286,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(340704,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(21294,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(56,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(715,1), 's': 9},
                                {'c': 6, 'coefficient': Rational(-1144,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(468,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(-52,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(637065,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(3146000,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(1132560,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(37440,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(65,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(566280,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(5096520,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(3539250,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(251680,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(1170,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(360360,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(5765760,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(7297290,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(1001000,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(10010,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(162162,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(4612608,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(10378368,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(2594592,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(50050,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(50050,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(2594592,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(10378368,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(4612608,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(162162,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(10010,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(1001000,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(7297290,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(5765760,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(360360,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(1170,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(251680,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(3539250,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(5096520,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(566280,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(65,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(37440,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(1132560,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(3146000,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(637065,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-52,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(468,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-1144,1), 's': 6},
                                {'c': 9, 'coefficient': Rational(715,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(56,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(21294,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(340704,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(286286,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(630,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(47320,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(106470,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(2240,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(23660,1)), 's': 5}
                            ]
                        },
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(2380,1)), 's': 4}]}
                    ],
                    [
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(680,1)), 's': 14}]},
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(7840,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(360,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(41405,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(8820,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(45,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(364,1), 's': 11},
                                {'c': 4, 'coefficient': Rational(-273,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(42,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(286286,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(340704,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(21294,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(56,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(440440,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(990990,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(131040,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(910,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(495495,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(1981980,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(495495,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(7280,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(411840,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(2837835,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(1261260,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(35035,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(252252,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(2965248,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(2270268,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(112112,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(112112,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(2270268,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(2965248,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(252252,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(35035,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(1261260,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(2837835,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(411840,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(7280,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(495495,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(1981980,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(495495,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(910,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(131040,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(990990,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(440440,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(56,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(21294,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(340704,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(286286,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-42,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(273,1), 's': 4},
                                {'c': 11, 'coefficient': Rational(-364,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(45,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(8820,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(41405,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(360,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(7840,1)), 's': 4}
                            ]
                        },
                        {'terms': [{'c': 14, 'coefficient': -sqrt(Rational(680,1)), 's': 3}]}
                    ],
                    [
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(136,1)), 's': 15}]},
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(1800,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(32,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(105,1), 's': 13},
                                {'c': 2, 'coefficient': Rational(-30,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(41405,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(8820,1)), 's': 14},
                                {'c': 1, 'coefficient': sqrt(Rational(45,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(106470,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(47320,1)), 's': 13},
                                {'c': 2, 'coefficient': sqrt(Rational(630,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(198198,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(163800,1)), 's': 12},
                                {'c': 3, 'coefficient': sqrt(Rational(4550,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(275275,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(396396,1)), 's': 11},
                                {'c': 4, 'coefficient': sqrt(Rational(20475,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(289575,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(700700,1)), 's': 10},
                                {'c': 5, 'coefficient': sqrt(Rational(63063,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(231660,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(926640,1)), 's': 9},
                                {'c': 6, 'coefficient': sqrt(Rational(140140,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(140140,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(926640,1)), 's': 8},
                                {'c': 7, 'coefficient': sqrt(Rational(231660,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(63063,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(700700,1)), 's': 7},
                                {'c': 8, 'coefficient': sqrt(Rational(289575,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(20475,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(396396,1)), 's': 6},
                                {'c': 9, 'coefficient': sqrt(Rational(275275,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(4550,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(163800,1)), 's': 5},
                                {'c': 10, 'coefficient': sqrt(Rational(198198,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(630,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(47320,1)), 's': 4},
                                {'c': 11, 'coefficient': sqrt(Rational(106470,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(45,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(8820,1)), 's': 3},
                                {'c': 12, 'coefficient': sqrt(Rational(41405,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-30,1), 's': 2},
                                {'c': 13, 'coefficient': Rational(105,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(32,1)), 's': 1},
                                {'c': 14, 'coefficient': sqrt(Rational(1800,1)), 's': 3}
                            ]
                        },
                        {'terms': [{'c': 15, 'coefficient': sqrt(Rational(136,1)), 's': 2}]}
                    ],
                    [
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(17,1)), 's': 16}]},
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(16,1), 's': 15},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': sqrt(Rational(1800,1)), 's': 14},
                                {'c': 1, 'coefficient': -sqrt(Rational(32,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(7840,1)), 's': 13},
                                {'c': 2, 'coefficient': -sqrt(Rational(360,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(23660,1)), 's': 12},
                                {'c': 3, 'coefficient': -sqrt(Rational(2240,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(52416,1)), 's': 11},
                                {'c': 4, 'coefficient': -sqrt(Rational(9100,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(88088,1)), 's': 10},
                                {'c': 5, 'coefficient': -sqrt(Rational(26208,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(114400,1)), 's': 9},
                                {'c': 6, 'coefficient': -sqrt(Rational(56056,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(115830,1)), 's': 8},
                                {'c': 7, 'coefficient': -sqrt(Rational(91520,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(91520,1)), 's': 7},
                                {'c': 8, 'coefficient': -sqrt(Rational(115830,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(56056,1)), 's': 6},
                                {'c': 9, 'coefficient': -sqrt(Rational(114400,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(26208,1)), 's': 5},
                                {'c': 10, 'coefficient': -sqrt(Rational(88088,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(9100,1)), 's': 4},
                                {'c': 11, 'coefficient': -sqrt(Rational(52416,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(2240,1)), 's': 3},
                                {'c': 12, 'coefficient': -sqrt(Rational(23660,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(360,1)), 's': 2},
                                {'c': 13, 'coefficient': -sqrt(Rational(7840,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(32,1)), 's': 1},
                                {'c': 14, 'coefficient': -sqrt(Rational(1800,1)), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 15, 'coefficient': Rational(-16,1), 's': 2}
                            ]
                        },
                        {'terms': [{'c': 16, 'coefficient': -sqrt(Rational(17,1)), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 17}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(17,1)), 's': 16}]},
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(136,1)), 's': 15}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(680,1)), 's': 14}]},
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(2380,1)), 's': 13}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(6188,1)), 's': 12}]},
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(12376,1)), 's': 11}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(19448,1)), 's': 10}]},
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(24310,1)), 's': 9}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(24310,1)), 's': 8}]},
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(19448,1)), 's': 7}]},
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(12376,1)), 's': 6}]},
                        {'terms': [{'c': 12, 'coefficient': sqrt(Rational(6188,1)), 's': 5}]},
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(2380,1)), 's': 4}]},
                        {'terms': [{'c': 14, 'coefficient': sqrt(Rational(680,1)), 's': 3}]},
                        {'terms': [{'c': 15, 'coefficient': sqrt(Rational(136,1)), 's': 2}]},
                        {'terms': [{'c': 16, 'coefficient': sqrt(Rational(17,1)), 's': 1}]},
                        {'terms': [{'c': 17, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 17
            },
            {
                'entries': [
                    [
                        {'terms': [{'c': 19, 'coefficient': Rational(1,1), 's': 0}]},
                        {'terms': [{'c': 18, 'coefficient': -sqrt(Rational(19,1)), 's': 1}]},
                        {'terms': [{'c': 17, 'coefficient': sqrt(Rational(171,1)), 's': 2}]},
                        {'terms': [{'c': 16, 'coefficient': -sqrt(Rational(969,1)), 's': 3}]},
                        {'terms': [{'c': 15, 'coefficient': sqrt(Rational(3876,1)), 's': 4}]},
                        {'terms': [{'c': 14, 'coefficient': -sqrt(Rational(11628,1)), 's': 5}]},
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(27132,1)), 's': 6}]},
                        {'terms': [{'c': 12, 'coefficient': -sqrt(Rational(50388,1)), 's': 7}]},
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(75582,1)), 's': 8}]},
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(92378,1)), 's': 9}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(92378,1)), 's': 10}]},
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(75582,1)), 's': 11}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(50388,1)), 's': 12}]},
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(27132,1)), 's': 13}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(11628,1)), 's': 14}]},
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(3876,1)), 's': 15}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(969,1)), 's': 16}]},
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(171,1)), 's': 17}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(19,1)), 's': 18}]},
                        {'terms': [{'c': 0, 'coefficient': Rational(-1,1), 's': 19}]}
                    ],
                    [
                        {'terms': [{'c': 18, 'coefficient': sqrt(Rational(19,1)), 's': 1}]},
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-18,1), 's': 2}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(-6,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(51,1), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(459,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(13056,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(3264,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(45900,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(15300,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(119952,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(51408,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(241332,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(129948,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(381888,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(254592,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(481338,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(393822,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(486200,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(486200,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(393822,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(481338,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(254592,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(381888,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(129948,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(241332,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(51408,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(119952,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(15300,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(45900,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(3264,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(13056,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(459,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(51,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-6,1), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(-18,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 19}
                            ]
                        },
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(19,1)), 's': 18}]}
                    ],
                    [
                        {'terms': [{'c': 17, 'coefficient': sqrt(Rational(171,1)), 's': 2}]},
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(6,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(-51,1), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-34,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(136,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(51,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(13056,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(81600,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(816,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(81600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(249900,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(6800,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(333200,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(563108,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(35700,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(965328,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(965328,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(129948,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(2079168,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(1283568,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(346528,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(3422848,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(1337050,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(700128,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(4375800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(1093950,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(1093950,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(4375800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(700128,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(1337050,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(3422848,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(346528,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(1283568,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(2079168,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(129948,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(965328,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(965328,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(35700,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(563108,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(333200,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(6800,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(249900,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(81600,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(816,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(81600,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(13056,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(51,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(-136,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(34,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(51,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-6,1), 's': 18}
                            ]
                        },
                        {'terms': [{'c': 2, 'coefficient': -sqrt(Rational(171,1)), 's': 17}]}
                    ],
                    [
                        {'terms': [{'c': 16, 'coefficient': sqrt(Rational(969,1)), 's': 3}]},
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(459,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(13056,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(51,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(13056,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(81600,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-48,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(360,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-560,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(-8,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(180,1), 's': 3},
                                {'c': 14, 'coefficient': Rational(-840,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(910,1), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1200,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(235200,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(2484300,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(1589952,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(11200,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(1064700,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(6132672,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(2290288,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(63700,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(3302208,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(11099088,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(2516800,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(244608,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(7399392,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(15100800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(2123550,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(672672,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(12355200,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(15637050,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(1372800,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(1372800,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(15637050,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(12355200,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(672672,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(2123550,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(15100800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(7399392,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(244608,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(2516800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(11099088,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(3302208,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(63700,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(2290288,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(6132672,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(1064700,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(11200,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(1589952,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(2484300,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(235200,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(1200,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(910,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-840,1), 's': 14},
                                {'c': 3, 'coefficient': Rational(180,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-8,1), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(-560,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(360,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(-48,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(81600,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(13056,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(51,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': -sqrt(Rational(13056,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(459,1)), 's': 17}
                            ]
                        },
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(969,1)), 's': 16}]}
                    ],
                    [
                        {'terms': [{'c': 15, 'coefficient': sqrt(Rational(3876,1)), 's': 4}]},
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(3264,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(45900,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(816,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(81600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(249900,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(8,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(-180,1), 's': 3},
                                {'c': 14, 'coefficient': Rational(840,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(-910,1), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-60,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(630,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-1820,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(1365,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(75,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(58800,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(2484300,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(9937200,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(3006003,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1575,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(473200,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(9582300,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(20612592,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(3578575,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(15925,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(2293200,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(24972948,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(30830800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(3185325,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(95550,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(7399392,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(46246200,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(33976800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(2123550,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(378378,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(16816800,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(62548200,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(27799200,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(1051050,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1051050,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(27799200,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(62548200,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(16816800,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(378378,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(2123550,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(33976800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(46246200,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(7399392,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(95550,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(3185325,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(30830800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(24972948,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(2293200,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(15925,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(3578575,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(20612592,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(9582300,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(473200,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(1575,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(3006003,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(9937200,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(2484300,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(58800,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(75,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(-1365,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(1820,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(-630,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(60,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(910,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-840,1), 's': 14},
                                {'c': 3, 'coefficient': Rational(180,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-8,1), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(249900,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(81600,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(816,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(45900,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(3264,1)), 's': 16}
                            ]
                        },
                        {'terms': [{'c': 4, 'coefficient': -sqrt(Rational(3876,1)), 's': 15}]}
                    ],
                    [
                        {'terms': [{'c': 14, 'coefficient': sqrt(Rational(11628,1)), 's': 5}]},
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(15300,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(119952,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(6800,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(333200,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(563108,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1200,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(235200,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(2484300,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(1589952,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(75,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(58800,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(2484300,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(9937200,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(3006003,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-70,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(910,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-3640,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(5005,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-2002,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(84,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(88725,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(5678400,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(42942900,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(42942900,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(3864861,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1911,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(764400,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(23123100,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(92492400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(52026975,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(2718144,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(20384,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(3853850,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(61661600,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(138738600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(45302400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(1387386,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(126126,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(12612600,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(113513400,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(148262400,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(28378350,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(504504,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(504504,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(28378350,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(148262400,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(113513400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(12612600,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(126126,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1387386,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(45302400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(138738600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(61661600,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(3853850,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(20384,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(2718144,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(52026975,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(92492400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(23123100,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(764400,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(1911,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(3864861,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(42942900,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(42942900,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(5678400,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(88725,1)), 's': 16},
                                {'c': 1, 'coefficient': -sqrt(Rational(84,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(-2002,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(5005,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(-3640,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(910,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(-70,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(3006003,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(9937200,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(2484300,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(58800,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(75,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(1589952,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(2484300,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(235200,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(1200,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(563108,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(333200,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(6800,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': -sqrt(Rational(119952,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(15300,1)), 's': 15}
                            ]
                        },
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(11628,1)), 's': 14}]}
                    ],
                    [
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(27132,1)), 's': 6}]},
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(51408,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(241332,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(35700,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(965328,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(965328,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(11200,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(1064700,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(6132672,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(2290288,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1575,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(473200,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(9582300,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(20612592,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(3578575,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(84,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(88725,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(5678400,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(42942900,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(42942900,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(3864861,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-78,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(1170,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-5720,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(10725,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-7722,1), 's': 10},
                                {'c': 7, 'coefficient': Rational(1716,1), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(91,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(117936,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(9909900,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(110110000,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(200675475,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(57081024,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(1585584,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2184,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1057056,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(41291250,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(237837600,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(237837600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(38054016,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(594594,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(24024,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(5405400,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(109459350,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(345945600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(194594400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(17513496,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(150150,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(150150,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(17513496,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(194594400,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(345945600,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(109459350,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(5405400,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(24024,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(594594,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(38054016,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(237837600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(237837600,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(41291250,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(1057056,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(2184,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1585584,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(57081024,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(200675475,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(110110000,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(9909900,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(117936,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(91,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': Rational(-1716,1), 's': 7},
                                {'c': 10, 'coefficient': Rational(7722,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(-10725,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(5720,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(-1170,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(78,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(3864861,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(42942900,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(42942900,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(5678400,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(88725,1)), 's': 16},
                                {'c': 1, 'coefficient': -sqrt(Rational(84,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(3578575,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(20612592,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(9582300,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(473200,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(1575,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(2290288,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(6132672,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(1064700,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(11200,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(965328,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(965328,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(35700,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(241332,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(51408,1)), 's': 14}
                            ]
                        },
                        {'terms': [{'c': 6, 'coefficient': -sqrt(Rational(27132,1)), 's': 13}]}
                    ],
                    [
                        {'terms': [{'c': 12, 'coefficient': sqrt(Rational(50388,1)), 's': 7}]},
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(129948,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(381888,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(129948,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(2079168,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(1283568,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(63700,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(3302208,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(11099088,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(2516800,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(15925,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(2293200,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(24972948,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(30830800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(3185325,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1911,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(764400,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(23123100,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(92492400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(52026975,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(2718144,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(91,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(117936,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(9909900,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(110110000,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(200675475,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(57081024,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(1585584,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-84,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(1386,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-7700,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(17325,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-16632,1), 's': 10},
                                {'c': 7, 'coefficient': Rational(6468,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-792,1), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(96,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(142296,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(14229600,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(200103750,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(512265600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(251010144,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(20490624,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(163350,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2376,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1293600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(58939650,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(419126400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(570477600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(150885504,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(6548850,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(26400,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(26400,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(6548850,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(150885504,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(570477600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(419126400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(58939650,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(1293600,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(2376,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(163350,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(20490624,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(251010144,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(512265600,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(200103750,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(14229600,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(142296,1)), 's': 16},
                                {'c': 1, 'coefficient': -sqrt(Rational(96,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': Rational(-792,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(6468,1), 's': 7},
                                {'c': 10, 'coefficient': Rational(-16632,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(17325,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(-7700,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(1386,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(-84,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1585584,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(57081024,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(200675475,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(110110000,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(9909900,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(117936,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(91,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(2718144,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(52026975,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(92492400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(23123100,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(764400,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(1911,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(3185325,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(30830800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(24972948,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(2293200,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(15925,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(2516800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(11099088,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(3302208,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(63700,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(1283568,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(2079168,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(129948,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': -sqrt(Rational(381888,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(129948,1)), 's': 13}
                            ]
                        },
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(50388,1)), 's': 12}]}
                    ],
                    [
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(75582,1)), 's': 8}]},
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(254592,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(481338,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(346528,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(3422848,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(1337050,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(244608,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(7399392,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(15100800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(2123550,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(95550,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(7399392,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(46246200,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(33976800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(2123550,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(20384,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(3853850,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(61661600,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(138738600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(45302400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(1387386,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2184,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1057056,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(41291250,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(237837600,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(237837600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(38054016,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(594594,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(96,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(142296,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(14229600,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(200103750,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(512265600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(251010144,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(20490624,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(163350,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-88,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(1540,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-9240,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(23100,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-25872,1), 's': 10},
                                {'c': 7, 'coefficient': Rational(12936,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-2640,1), 's': 14},
                                {'c': 3, 'coefficient': Rational(165,1), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(99,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(158400,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(17463600,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(279417600,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(855716400,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(547658496,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(69854400,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(1425600,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(2475,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2475,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1425600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(69854400,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(547658496,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(855716400,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(279417600,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(17463600,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(158400,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(99,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': Rational(-165,1), 's': 3},
                                {'c': 14, 'coefficient': Rational(2640,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(-12936,1), 's': 7},
                                {'c': 10, 'coefficient': Rational(25872,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(-23100,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(9240,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(-1540,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(88,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(163350,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(20490624,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(251010144,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(512265600,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(200103750,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(14229600,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(142296,1)), 's': 16},
                                {'c': 1, 'coefficient': -sqrt(Rational(96,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(594594,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(38054016,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(237837600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(237837600,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(41291250,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(1057056,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(2184,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1387386,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(45302400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(138738600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(61661600,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(3853850,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(20384,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(2123550,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(33976800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(46246200,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(7399392,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(95550,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(2123550,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(15100800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(7399392,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(244608,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(1337050,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(3422848,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(346528,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(481338,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(254592,1)), 's': 12}
                            ]
                        },
                        {'terms': [{'c': 8, 'coefficient': -sqrt(Rational(75582,1)), 's': 11}]}
                    ],
                    [
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(92378,1)), 's': 9}]},
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(393822,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(486200,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(700128,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(4375800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(1093950,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(672672,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(12355200,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(15637050,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(1372800,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(378378,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(16816800,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(62548200,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(27799200,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(1051050,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(126126,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(12612600,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(113513400,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(148262400,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(28378350,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(504504,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(24024,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(5405400,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(109459350,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(345945600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(194594400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(17513496,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(150150,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2376,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1293600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(58939650,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(419126400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(570477600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(150885504,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(6548850,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(26400,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(99,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(158400,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(17463600,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(279417600,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(855716400,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(547658496,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(69854400,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(1425600,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(2475,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-90,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(1620,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-10080,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(26460,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-31752,1), 's': 10},
                                {'c': 7, 'coefficient': Rational(17640,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-4320,1), 's': 14},
                                {'c': 3, 'coefficient': Rational(405,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-10,1), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(-10,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(405,1), 's': 3},
                                {'c': 14, 'coefficient': Rational(-4320,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(17640,1), 's': 7},
                                {'c': 10, 'coefficient': Rational(-31752,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(26460,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(-10080,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(1620,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(-90,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2475,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1425600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(69854400,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(547658496,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(855716400,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(279417600,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(17463600,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(158400,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(99,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(26400,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(6548850,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(150885504,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(570477600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(419126400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(58939650,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(1293600,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(2376,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(150150,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(17513496,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(194594400,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(345945600,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(109459350,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(5405400,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(24024,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(504504,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(28378350,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(148262400,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(113513400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(12612600,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(126126,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1051050,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(27799200,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(62548200,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(16816800,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(378378,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(1372800,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(15637050,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(12355200,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(672672,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(1093950,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(4375800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(700128,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': -sqrt(Rational(486200,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(393822,1)), 's': 11}
                            ]
                        },
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(92378,1)), 's': 10}]}
                    ],
                    [
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(92378,1)), 's': 10}]},
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(486200,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(393822,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(1093950,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(4375800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(700128,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(1372800,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(15637050,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(12355200,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(672672,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1051050,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(27799200,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(62548200,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(16816800,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(378378,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(504504,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(28378350,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(148262400,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(113513400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(12612600,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(126126,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(150150,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(17513496,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(194594400,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(345945600,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(109459350,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(5405400,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(24024,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(26400,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(6548850,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(150885504,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(570477600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(419126400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(58939650,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(1293600,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(2376,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2475,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1425600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(69854400,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(547658496,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(855716400,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(279417600,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(17463600,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(158400,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(99,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(10,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(-405,1), 's': 3},
                                {'c': 14, 'coefficient': Rational(4320,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(-17640,1), 's': 7},
                                {'c': 10, 'coefficient': Rational(31752,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(-26460,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(10080,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(-1620,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(90,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-90,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(1620,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-10080,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(26460,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-31752,1), 's': 10},
                                {'c': 7, 'coefficient': Rational(17640,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-4320,1), 's': 14},
                                {'c': 3, 'coefficient': Rational(405,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-10,1), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(99,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(158400,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(17463600,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(279417600,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(855716400,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(547658496,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(69854400,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(1425600,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(2475,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2376,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1293600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(58939650,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(419126400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(570477600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(150885504,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(6548850,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(26400,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(24024,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(5405400,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(109459350,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(345945600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(194594400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(17513496,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(150150,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(126126,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(12612600,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(113513400,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(148262400,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(28378350,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(504504,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(378378,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(16816800,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(62548200,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(27799200,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(1051050,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(672672,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(12355200,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(15637050,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(1372800,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(700128,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(4375800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(1093950,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(393822,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(486200,1)), 's': 10}
                            ]
                        },
                        {'terms': [{'c': 10, 'coefficient': -sqrt(Rational(92378,1)), 's': 9}]}
                    ],
                    [
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(75582,1)), 's': 11}]},
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(481338,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(254592,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(1337050,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(3422848,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(346528,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(2123550,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(15100800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(7399392,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(244608,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(2123550,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(33976800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(46246200,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(7399392,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(95550,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1387386,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(45302400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(138738600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(61661600,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(3853850,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(20384,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(594594,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(38054016,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(237837600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(237837600,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(41291250,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(1057056,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(2184,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(163350,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(20490624,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(251010144,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(512265600,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(200103750,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(14229600,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(142296,1)), 's': 16},
                                {'c': 1, 'coefficient': -sqrt(Rational(96,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': Rational(165,1), 's': 3},
                                {'c': 14, 'coefficient': Rational(-2640,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(12936,1), 's': 7},
                                {'c': 10, 'coefficient': Rational(-25872,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(23100,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(-9240,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(1540,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(-88,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2475,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1425600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(69854400,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(547658496,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(855716400,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(279417600,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(17463600,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(158400,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(99,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(99,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(158400,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(17463600,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(279417600,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(855716400,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(547658496,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(69854400,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(1425600,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(2475,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-88,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(1540,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-9240,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(23100,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-25872,1), 's': 10},
                                {'c': 7, 'coefficient': Rational(12936,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-2640,1), 's': 14},
                                {'c': 3, 'coefficient': Rational(165,1), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(96,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(142296,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(14229600,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(200103750,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(512265600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(251010144,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(20490624,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(163350,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2184,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1057056,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(41291250,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(237837600,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(237837600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(38054016,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(594594,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(20384,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(3853850,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(61661600,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(138738600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(45302400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(1387386,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(95550,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(7399392,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(46246200,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(33976800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(2123550,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(244608,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(7399392,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(15100800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(2123550,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(346528,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(3422848,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(1337050,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': -sqrt(Rational(254592,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(481338,1)), 's': 9}
                            ]
                        },
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(75582,1)), 's': 8}]}
                    ],
                    [
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(50388,1)), 's': 12}]},
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(381888,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(129948,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(1283568,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(2079168,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(129948,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(2516800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(11099088,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(3302208,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(63700,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(3185325,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(30830800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(24972948,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(2293200,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(15925,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(2718144,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(52026975,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(92492400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(23123100,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(764400,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(1911,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1585584,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(57081024,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(200675475,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(110110000,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(9909900,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(117936,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(91,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': Rational(792,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(-6468,1), 's': 7},
                                {'c': 10, 'coefficient': Rational(16632,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(-17325,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(7700,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(-1386,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(84,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(163350,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(20490624,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(251010144,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(512265600,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(200103750,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(14229600,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(142296,1)), 's': 16},
                                {'c': 1, 'coefficient': -sqrt(Rational(96,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(26400,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(6548850,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(150885504,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(570477600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(419126400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(58939650,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(1293600,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(2376,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2376,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1293600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(58939650,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(419126400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(570477600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(150885504,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(6548850,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(26400,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(96,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(142296,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(14229600,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(200103750,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(512265600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(251010144,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(20490624,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(163350,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-84,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(1386,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-7700,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(17325,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-16632,1), 's': 10},
                                {'c': 7, 'coefficient': Rational(6468,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-792,1), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(91,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(117936,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(9909900,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(110110000,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(200675475,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(57081024,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(1585584,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1911,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(764400,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(23123100,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(92492400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(52026975,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(2718144,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(15925,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(2293200,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(24972948,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(30830800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(3185325,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(63700,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(3302208,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(11099088,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(2516800,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(129948,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(2079168,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(1283568,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(129948,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(381888,1)), 's': 8}
                            ]
                        },
                        {'terms': [{'c': 12, 'coefficient': -sqrt(Rational(50388,1)), 's': 7}]}
                    ],
                    [
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(27132,1)), 's': 13}]},
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(241332,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(51408,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(965328,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(965328,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(35700,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(2290288,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(6132672,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(1064700,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(11200,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(3578575,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(20612592,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(9582300,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(473200,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(1575,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(3864861,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(42942900,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(42942900,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(5678400,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(88725,1)), 's': 16},
                                {'c': 1, 'coefficient': -sqrt(Rational(84,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': Rational(1716,1), 's': 7},
                                {'c': 10, 'coefficient': Rational(-7722,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(10725,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(-5720,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(1170,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(-78,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1585584,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(57081024,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(200675475,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(110110000,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(9909900,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(117936,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(91,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(594594,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(38054016,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(237837600,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(237837600,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(41291250,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(1057056,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(2184,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(150150,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(17513496,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(194594400,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(345945600,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(109459350,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(5405400,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(24024,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(24024,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(5405400,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(109459350,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(345945600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(194594400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(17513496,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(150150,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(2184,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(1057056,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(41291250,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(237837600,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(237837600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(38054016,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(594594,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(91,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(117936,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(9909900,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(110110000,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(200675475,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(57081024,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(1585584,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-78,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(1170,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-5720,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(10725,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-7722,1), 's': 10},
                                {'c': 7, 'coefficient': Rational(1716,1), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(84,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(88725,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(5678400,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(42942900,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(42942900,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(3864861,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1575,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(473200,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(9582300,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(20612592,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(3578575,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(11200,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(1064700,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(6132672,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(2290288,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(35700,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(965328,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(965328,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': -sqrt(Rational(51408,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(241332,1)), 's': 7}
                            ]
                        },
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(27132,1)), 's': 6}]}
                    ],
                    [
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(11628,1)), 's': 14}]},
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(119952,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(15300,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(563108,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(333200,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(6800,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(1589952,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(2484300,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(235200,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(1200,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(3006003,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(9937200,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(2484300,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(58800,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(75,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': Rational(2002,1), 's': 9},
                                {'c': 8, 'coefficient': Rational(-5005,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(3640,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(-910,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(70,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(3864861,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(42942900,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(42942900,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(5678400,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(88725,1)), 's': 16},
                                {'c': 1, 'coefficient': -sqrt(Rational(84,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(2718144,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(52026975,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(92492400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(23123100,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(764400,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(1911,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1387386,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(45302400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(138738600,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(61661600,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(3853850,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(20384,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(504504,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(28378350,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(148262400,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(113513400,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(12612600,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(126126,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(126126,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(12612600,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(113513400,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(148262400,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(28378350,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(504504,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(20384,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(3853850,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(61661600,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(138738600,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(45302400,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(1387386,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1911,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(764400,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(23123100,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(92492400,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(52026975,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(2718144,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(84,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(88725,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(5678400,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(42942900,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(42942900,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(3864861,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-70,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(910,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-3640,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(5005,1), 's': 8},
                                {'c': 9, 'coefficient': Rational(-2002,1), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(75,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(58800,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(2484300,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(9937200,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(3006003,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1200,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(235200,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(2484300,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(1589952,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(6800,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(333200,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(563108,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(15300,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(119952,1)), 's': 6}
                            ]
                        },
                        {'terms': [{'c': 14, 'coefficient': -sqrt(Rational(11628,1)), 's': 5}]}
                    ],
                    [
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(3876,1)), 's': 15}]},
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(45900,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(3264,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(249900,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(81600,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(816,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(910,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-840,1), 's': 14},
                                {'c': 3, 'coefficient': Rational(180,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-8,1), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': Rational(1365,1), 's': 11},
                                {'c': 6, 'coefficient': Rational(-1820,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(630,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(-60,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(3006003,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(9937200,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(2484300,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(58800,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(75,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(3578575,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(20612592,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(9582300,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(473200,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(1575,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(3185325,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(30830800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(24972948,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(2293200,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(15925,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(2123550,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(33976800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(46246200,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(7399392,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(95550,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(1051050,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(27799200,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(62548200,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(16816800,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(378378,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(378378,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(16816800,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(62548200,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(27799200,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(1051050,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(95550,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(7399392,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(46246200,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(33976800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(2123550,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(15925,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(2293200,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(24972948,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(30830800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(3185325,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1575,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(473200,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(9582300,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(20612592,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(3578575,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(75,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(58800,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(2484300,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(9937200,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(3006003,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-60,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(630,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-1820,1), 's': 6},
                                {'c': 11, 'coefficient': Rational(1365,1), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(-8,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(180,1), 's': 3},
                                {'c': 14, 'coefficient': Rational(-840,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(910,1), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(816,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(81600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(249900,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': -sqrt(Rational(3264,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(45900,1)), 's': 5}
                            ]
                        },
                        {'terms': [{'c': 15, 'coefficient': sqrt(Rational(3876,1)), 's': 4}]}
                    ],
                    [
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(969,1)), 's': 16}]},
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(13056,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(459,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(81600,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(13056,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(51,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': Rational(560,1), 's': 13},
                                {'c': 4, 'coefficient': Rational(-360,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(48,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': Rational(910,1), 's': 12},
                                {'c': 5, 'coefficient': Rational(-840,1), 's': 14},
                                {'c': 3, 'coefficient': Rational(180,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-8,1), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(1589952,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(2484300,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(235200,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(1200,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(2290288,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(6132672,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(1064700,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(11200,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(2516800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(11099088,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(3302208,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(63700,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(2123550,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(15100800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(7399392,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(244608,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(1372800,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(15637050,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(12355200,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(672672,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(672672,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(12355200,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(15637050,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(1372800,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(244608,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(7399392,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(15100800,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(2123550,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(63700,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(3302208,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(11099088,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(2516800,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(11200,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(1064700,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(6132672,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(2290288,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(1200,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(235200,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(2484300,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(1589952,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(8,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(-180,1), 's': 3},
                                {'c': 14, 'coefficient': Rational(840,1), 's': 5},
                                {'c': 12, 'coefficient': Rational(-910,1), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-48,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(360,1), 's': 4},
                                {'c': 13, 'coefficient': Rational(-560,1), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': -sqrt(Rational(51,1)), 's': 1},
                                {'c': 16, 'coefficient': sqrt(Rational(13056,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(81600,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(459,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(13056,1)), 's': 4}
                            ]
                        },
                        {'terms': [{'c': 16, 'coefficient': -sqrt(Rational(969,1)), 's': 3}]}
                    ],
                    [
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(171,1)), 's': 17}]},
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(51,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-6,1), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': Rational(136,1), 's': 15},
                                {'c': 2, 'coefficient': Rational(-34,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(81600,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(13056,1)), 's': 16},
                                {'c': 1, 'coefficient': sqrt(Rational(51,1)), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(249900,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(81600,1)), 's': 15},
                                {'c': 2, 'coefficient': sqrt(Rational(816,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(563108,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(333200,1)), 's': 14},
                                {'c': 3, 'coefficient': sqrt(Rational(6800,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(965328,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(965328,1)), 's': 13},
                                {'c': 4, 'coefficient': sqrt(Rational(35700,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(1283568,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(2079168,1)), 's': 12},
                                {'c': 5, 'coefficient': sqrt(Rational(129948,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(1337050,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(3422848,1)), 's': 11},
                                {'c': 6, 'coefficient': sqrt(Rational(346528,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(1093950,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(4375800,1)), 's': 10},
                                {'c': 7, 'coefficient': sqrt(Rational(700128,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(700128,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(4375800,1)), 's': 9},
                                {'c': 8, 'coefficient': sqrt(Rational(1093950,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(346528,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(3422848,1)), 's': 8},
                                {'c': 9, 'coefficient': sqrt(Rational(1337050,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(129948,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(2079168,1)), 's': 7},
                                {'c': 10, 'coefficient': sqrt(Rational(1283568,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(35700,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(965328,1)), 's': 6},
                                {'c': 11, 'coefficient': sqrt(Rational(965328,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(6800,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(333200,1)), 's': 5},
                                {'c': 12, 'coefficient': sqrt(Rational(563108,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(816,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(81600,1)), 's': 4},
                                {'c': 13, 'coefficient': sqrt(Rational(249900,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': sqrt(Rational(51,1)), 's': 1},
                                {'c': 16, 'coefficient': -sqrt(Rational(13056,1)), 's': 3},
                                {'c': 14, 'coefficient': sqrt(Rational(81600,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-34,1), 's': 2},
                                {'c': 15, 'coefficient': Rational(136,1), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(-6,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(51,1), 's': 3}
                            ]
                        },
                        {'terms': [{'c': 17, 'coefficient': sqrt(Rational(171,1)), 's': 2}]}
                    ],
                    [
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(19,1)), 's': 18}]},
                        {
                            'terms': [
                                {'c': 2, 'coefficient': Rational(18,1), 's': 17},
                                {'c': 0, 'coefficient': Rational(-1,1), 's': 19}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 3, 'coefficient': Rational(51,1), 's': 16},
                                {'c': 1, 'coefficient': Rational(-6,1), 's': 18}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 4, 'coefficient': sqrt(Rational(13056,1)), 's': 15},
                                {'c': 2, 'coefficient': -sqrt(Rational(459,1)), 's': 17}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 5, 'coefficient': sqrt(Rational(45900,1)), 's': 14},
                                {'c': 3, 'coefficient': -sqrt(Rational(3264,1)), 's': 16}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 6, 'coefficient': sqrt(Rational(119952,1)), 's': 13},
                                {'c': 4, 'coefficient': -sqrt(Rational(15300,1)), 's': 15}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 7, 'coefficient': sqrt(Rational(241332,1)), 's': 12},
                                {'c': 5, 'coefficient': -sqrt(Rational(51408,1)), 's': 14}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 8, 'coefficient': sqrt(Rational(381888,1)), 's': 11},
                                {'c': 6, 'coefficient': -sqrt(Rational(129948,1)), 's': 13}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 9, 'coefficient': sqrt(Rational(481338,1)), 's': 10},
                                {'c': 7, 'coefficient': -sqrt(Rational(254592,1)), 's': 12}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 10, 'coefficient': sqrt(Rational(486200,1)), 's': 9},
                                {'c': 8, 'coefficient': -sqrt(Rational(393822,1)), 's': 11}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 11, 'coefficient': sqrt(Rational(393822,1)), 's': 8},
                                {'c': 9, 'coefficient': -sqrt(Rational(486200,1)), 's': 10}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 12, 'coefficient': sqrt(Rational(254592,1)), 's': 7},
                                {'c': 10, 'coefficient': -sqrt(Rational(481338,1)), 's': 9}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 13, 'coefficient': sqrt(Rational(129948,1)), 's': 6},
                                {'c': 11, 'coefficient': -sqrt(Rational(381888,1)), 's': 8}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 14, 'coefficient': sqrt(Rational(51408,1)), 's': 5},
                                {'c': 12, 'coefficient': -sqrt(Rational(241332,1)), 's': 7}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 15, 'coefficient': sqrt(Rational(15300,1)), 's': 4},
                                {'c': 13, 'coefficient': -sqrt(Rational(119952,1)), 's': 6}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 16, 'coefficient': sqrt(Rational(3264,1)), 's': 3},
                                {'c': 14, 'coefficient': -sqrt(Rational(45900,1)), 's': 5}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 17, 'coefficient': sqrt(Rational(459,1)), 's': 2},
                                {'c': 15, 'coefficient': -sqrt(Rational(13056,1)), 's': 4}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 18, 'coefficient': Rational(6,1), 's': 1},
                                {'c': 16, 'coefficient': Rational(-51,1), 's': 3}
                            ]
                        },
                        {
                            'terms': [
                                {'c': 19, 'coefficient': Rational(1,1), 's': 0},
                                {'c': 17, 'coefficient': Rational(-18,1), 's': 2}
                            ]
                        },
                        {'terms': [{'c': 18, 'coefficient': -sqrt(Rational(19,1)), 's': 1}]}
                    ],
                    [
                        {'terms': [{'c': 0, 'coefficient': Rational(1,1), 's': 19}]},
                        {'terms': [{'c': 1, 'coefficient': sqrt(Rational(19,1)), 's': 18}]},
                        {'terms': [{'c': 2, 'coefficient': sqrt(Rational(171,1)), 's': 17}]},
                        {'terms': [{'c': 3, 'coefficient': sqrt(Rational(969,1)), 's': 16}]},
                        {'terms': [{'c': 4, 'coefficient': sqrt(Rational(3876,1)), 's': 15}]},
                        {'terms': [{'c': 5, 'coefficient': sqrt(Rational(11628,1)), 's': 14}]},
                        {'terms': [{'c': 6, 'coefficient': sqrt(Rational(27132,1)), 's': 13}]},
                        {'terms': [{'c': 7, 'coefficient': sqrt(Rational(50388,1)), 's': 12}]},
                        {'terms': [{'c': 8, 'coefficient': sqrt(Rational(75582,1)), 's': 11}]},
                        {'terms': [{'c': 9, 'coefficient': sqrt(Rational(92378,1)), 's': 10}]},
                        {'terms': [{'c': 10, 'coefficient': sqrt(Rational(92378,1)), 's': 9}]},
                        {'terms': [{'c': 11, 'coefficient': sqrt(Rational(75582,1)), 's': 8}]},
                        {'terms': [{'c': 12, 'coefficient': sqrt(Rational(50388,1)), 's': 7}]},
                        {'terms': [{'c': 13, 'coefficient': sqrt(Rational(27132,1)), 's': 6}]},
                        {'terms': [{'c': 14, 'coefficient': sqrt(Rational(11628,1)), 's': 5}]},
                        {'terms': [{'c': 15, 'coefficient': sqrt(Rational(3876,1)), 's': 4}]},
                        {'terms': [{'c': 16, 'coefficient': sqrt(Rational(969,1)), 's': 3}]},
                        {'terms': [{'c': 17, 'coefficient': sqrt(Rational(171,1)), 's': 2}]},
                        {'terms': [{'c': 18, 'coefficient': sqrt(Rational(19,1)), 's': 1}]},
                        {'terms': [{'c': 19, 'coefficient': Rational(1,1), 's': 0}]}
                    ]
                ],
                'twoJ': 19
            }
        ]
    }
}
