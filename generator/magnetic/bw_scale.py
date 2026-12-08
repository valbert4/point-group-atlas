r"""The scale of the vectors of the bases of the groups of magnetic type III (magnetic/CONVENTIONS.md section 32.4,
magnetic-double/CONVENTIONS.md section 42.4).

Each vector is normalized by its own tot, so a positive real factor of its coefficients e_m cancels in its amplitudes:
- a single ket keeps only the phase of its coefficient, e/|e|, a root of unity;
- a vector of two or more kets is divided by the positive real factor that writes it shortest: the modulus of one of
  its coefficients whose phase is a root of unity, then its positive rational content; where no such factor writes it
  shorter than its positive rational content alone does (rotation/CONVENTIONS.md section 14.4), that rule stays.
The factor is positive, so the sign that the phase form picks stays, and so do the partner law and the action of the
representative on the normalized vectors.

The documents write a vector without a `factor` as c sum_m q_m |J m>, c the phase of its first coefficient, when c is
a root of unity other than +-1 and +-i and that print is no wider than sum_m e_m |J m> (`print_form`); the width that
chooses the factor above is the width of the print (`printed_width`).
"""
import cmath
import functools
import json
import math
from fractions import Fraction as Fr

from ..bases import section as BS
from ..exact import readable
from ..exact.cyclo import Cyc
from ..formats.typeset import visible
from ..tables.clebsch_gordan import inv


def root_of_unity(x):
    """(n, k) with x/|x| = zeta_n^k exactly (0 <= k < n), or None when the phase of x is no root of unity.  For x in
    Q(zeta_M), (x/|x|)^2 = x/conj(x) is a root of unity of Q(zeta_M), so n divides L = 2 lcm(M, 2)."""
    m = x.minimal()
    L = 2 * math.lcm(m.M, 2)
    t = cmath.phase(m.to_float()) / (2 * math.pi) * L
    r = round(t)
    if abs(t - r) > 1e-6:
        return None
    r %= L
    g = math.gcd(r, L)
    n, k = L // g, r // g
    y = m * Cyc.zeta(n, -k)
    return (n, k) if y == y.conjugate() and y.to_float().real > 0 else None


@functools.lru_cache(maxsize=None)
def _render(key):
    r = readable.render(json.loads(key))
    return r.tex, r.compound


def render(value):
    """(tex, compound) of an exact value, as the documents' factor() gives them."""
    return _render(json.dumps(value, sort_keys=True))


def _coefficient(value):
    """A value as the coefficient of a product, as profiles.coefficient writes it."""
    tex, compound = render(value)
    return "(%s)" % tex if compound else tex


def _plain_width(values):
    """The width (typeset.visible) of the coefficients and signs of sum_m e_m |J m>, as terms_of writes them."""
    out = []
    for value in values:
        tex, compound = render(value)
        if out and (compound or not tex.startswith("-")):
            out.append("+")
        out.append("(%s)" % tex if compound else "" if tex == "1" else "-" if tex == "-1" else tex)
    return visible(" ".join(out))


def print_form(values):
    """(c, [q_m], width): the coefficients e_m of a vector without a factor as the documents print them, c (Cyc) the
    phase of the first coefficient written once in front with q_m = e_m / c, or c None and q_m = e_m."""
    plain = _plain_width([x.to_json() for x in values])
    if len(values) > 1:
        ru = root_of_unity(values[0])
        if ru is not None and ru[0] not in (1, 2, 4):
            c = Cyc.zeta(*ru)
            qs = [x * Cyc.zeta(ru[0], -ru[1]) for x in values]
            width = visible(_coefficient(c.to_json())) + 2 + _plain_width([q.to_json() for q in qs])
            if width <= plain:
                return c, qs, width
    return None, values, plain


def printed_width(vec):
    """The width (typeset.visible) of the coefficients of a record vector as the documents print them
    (formats/bw_bases.terms_of), without its kets, which every scale of the vector shares."""
    if "factor" in vec:
        parts = []
        for i, c in enumerate(vec["components"]):
            n, d = c["q"]
            size = Fr(abs(n), d)
            body = "" if size == 1 else str(size)
            if i:
                parts.append("-" if n < 0 else "+")
            elif n < 0:
                body = "-" + body
            parts.append(body)
        return visible(_coefficient(vec["factor"])) + 2 + visible(" ".join(parts))
    return print_form([Cyc.from_json(c["e"]) for c in vec["components"]])[2]


def rational_form(keys, values, mu):
    """The vector of section 14.4: the nonzero components, each value in its minimal field, divided by the positive
    rational content of the coordinates, a common factor written once when every coefficient is a rational multiple
    of one irrational value."""
    comps = [dict(k, e=v.to_json()) for k, v in zip(keys, values) if not v.is_zero()]
    vec = {"mu": mu, "components": comps}
    lam = BS.content(vec)
    if lam != 1:
        for c in comps:
            c["e"] = BS.canon(BS.scale(c["e"], lam))
    BS._factor_out(vec)
    return vec


def _rational_modulus(x):
    """Whether |x| is rational."""
    n = (x * x.conjugate()).minimal()
    if not n.is_rational():
        return False
    q = n.as_fraction()
    return math.isqrt(q.numerator) ** 2 == q.numerator and math.isqrt(q.denominator) ** 2 == q.denominator


def scaled_vector(keys, values, mu):
    """One partner as the records' vector, its components `keys` ({m} or {twoM}, in the order of the components) with
    the coefficients `values` (Cyc), at the scale of this module."""
    nz = [(k, v) for k, v in zip(keys, values) if not v.is_zero()]
    if len(nz) == 1:
        k, x = nz[0]
        ru = root_of_unity(x)
        if ru is None:
            raise AssertionError("a single ket whose coefficient %r has no root of unity for its phase" % (x,))
        return {"mu": mu, "components": [dict(k, e=Cyc.zeta(*ru).to_json())]}
    ks, vals = [k for k, _ in nz], [v for _, v in nz]
    best = rational_form(ks, vals, mu)
    width = printed_width(best)
    seen = set()
    for x in vals:
        if _rational_modulus(x):
            continue
        ru = root_of_unity(x)
        if ru is None:
            continue
        s = (Cyc.zeta(*ru) * inv(x)).minimal()          # 1/|x|, a positive real number
        if s in seen:
            continue
        seen.add(s)
        form = rational_form(ks, [v * s for v in vals], mu)
        w = printed_width(form)
        if w < width:
            best, width = form, w
    return best


# ---------------------------------------------------------------- the splitting matrices
# A block S = E / sqrt(N) of splitting[].blocks (magnetic/CONVENTIONS.md section 33.1) takes the same scale: E is S
# divided by the modulus of one of its entries whose phase is a root of unity, the one that writes S shortest as the
# documents print it (formats/bw_bases.s_tex), then by its positive rational content; where no such modulus writes S
# shorter, E is S times a positive rational.  N = (E^dagger E)_11, so S is unchanged.

def coprime(E):
    """E scaled by a positive rational so that the power-basis coordinates of its entries (each at its least
    conductor) are coprime integers."""
    E = [[x.minimal() for x in row] for row in E]
    num, den = 0, 1
    for row in E:
        for x in row:
            for q in x.c:
                if q:
                    num = math.gcd(num, abs(q.numerator))
                    den = den * q.denominator // math.gcd(den, q.denominator)
    lam = Fr(den, num) if num else Fr(1)
    return [[(x * Cyc.rational(lam)).minimal() for x in row] for row in E]


def column_norm(E):
    """(E^dagger E)_11."""
    out = Cyc.zero()
    for row in E:
        if not row[0].is_zero():
            out = out + row[0].conjugate() * row[0]
    return out.minimal()


def rational_root(N):
    """sqrt(N) when it is rational, else None."""
    n = N.minimal()
    if not n.is_rational():
        return None
    q = n.as_fraction()
    a, b = math.isqrt(q.numerator), math.isqrt(q.denominator)
    return Fr(a, b) if a * a == q.numerator and b * b == q.denominator and q > 0 else None


def matrix_width(E, N):
    """The width (typeset.visible) of the nonzero entries of S = E / sqrt(N) as the documents print it: E / sqrt(N)
    itself when sqrt(N) is rational, else E followed by / sqrt(N)."""
    root = rational_root(N)
    w = 0
    for row in E:
        for x in row:
            if not x.is_zero():
                w += visible(render((x * Cyc.rational(1 / root)).to_json() if root else x.to_json())[0])
    if root is None:
        w += 1 + visible(r"\sqrt{%s}" % render(N.to_json())[0])
    return w


def scaled_matrix(B):
    """(E, N) with S = E / sqrt(N) the matrix B with unit columns, at the scale above."""
    E = coprime(B)
    N = column_norm(E)
    best, width = (E, N), matrix_width(E, N)
    seen = set()
    for row in E:
        for x in row:
            if x.is_zero() or _rational_modulus(x):
                continue
            ru = root_of_unity(x)
            if ru is None:
                continue
            s = (Cyc.zeta(*ru) * inv(x)).minimal()          # 1/|x|, a positive real number
            if s in seen:
                continue
            seen.add(s)
            E1 = coprime([[y * s for y in r] for r in E])
            N1 = column_norm(E1)
            w = matrix_width(E1, N1)
            if w < width:
                best, width = (E1, N1), w
    E1, N1 = best
    ratio = None
    for rb, re_ in zip(B, E1):
        for xb, xe in zip(rb, re_):
            if xb.is_zero() != xe.is_zero():
                raise AssertionError("a stored splitting block that is not a multiple of S")
            if xb.is_zero():
                continue
            q = (xe * inv(xb)).minimal()
            if q != q.conjugate() or q.to_float().real <= 0 or (ratio is not None and q != ratio):
                raise AssertionError("a stored splitting block that is not a positive multiple of S")
            ratio = q
    return E1, N1
