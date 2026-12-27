"""Interval Taylor proof for the elliptic passages with eccentricity at least 0.999."""

from flint import arb as A, ctx
from functools import cache
import json

ctx.prec = 112
N = 9


@cache
def grid(n, part):
    h = A(4) / n
    eta = A(2 * part + 1, 1) / (1999 * 8)
    mu = (1 + eta).sqrt()

    def reciprocal(a):
        b = [1 / a[0]]
        for j in range(1, N):
            b.append(-sum(a[i] * b[j - i] for i in range(1, min(j + 1, len(a)))) / a[0])
        return b

    def product(a, b):
        return [
            sum(a[i] * b[j - i] for i in range(min(j + 1, len(a)))) for j in range(N)
        ]

    def coeff(u):
        p = [1 + u * u, 2 * u, A(1)]
        d = [1 + eta * u * u, 2 * eta * u, eta]
        r = reciprocal(p)
        g = reciprocal(d)
        w = [A(3) / 5 * mu * z for z in product(d, product(r, r))]
        b = [mu * z for z in product(p, product(g, g))]
        return b, r, w

    return h, [(coeff(i * h), coeff(i * h + A(0, h))) for i in range(n)]


def jet(x, y, coef, m):
    b, r, w = coef
    X = [x]
    Y = [y]
    s, c = x.sin_cos()
    S = [s]
    C = [c]
    dx = []
    for j in range(m):
        dx.append(4 * r[j] - 2 * sum(b[i] * Y[j - i] for i in range(j + 1)))
        X.append(dx[-1] / (j + 1))
        Y.append(sum(w[i] * S[j - i] for i in range(j + 1)) / (j + 1))
        if j + 1 < m:
            S.append(sum(dx[i] * C[j - i] for i in range(j + 1)) / (j + 1))
            C.append(-sum(dx[i] * S[j - i] for i in range(j + 1)) / (j + 1))
    return X, Y


def half(theta, y, part, n=192):
    h, steps = grid(n, part)
    x = -2 * theta
    for point, wide in steps:
        # Real path: |y'|<=1, |x'|<=4+2 |b| |y|.
        Y = y + A(0, h)
        X = x + A(0, h * (4 + 2 * abs(wide[0][0]) * abs(Y)))
        a, b = jet(x, y, point, N - 1)
        c, d = jet(X, Y, wide, N)
        x, y = c[-1], d[-1]
        for v, w in zip(a[::-1], b[::-1]):
            x = v + h * x
            y = w + h * y
    return y


def coords(row, i, sign, t):
    a, b, c, d, e, f = row
    g, h = (sign, t) if i == 0 else (t, sign)
    return (a + c * g + d * h) / A(10**6), (b + e * g + f * h) / A(10**6)


def certify(job):
    j, row, i, sgn, target, part = job

    def visit(b, k):
        t = A(b, 1) / 2**k
        th, y = coords(row, i, sgn, t)
        if i == 0:
            th = -th
        result = half(th, y, part)
        if sgn * (result - A(target) / 100) > A(1) / 250:
            return 1, k
        assert k < 9, (j, i, sgn, b, k, str(result))
        r, v = visit(2 * b - 1, k + 1)
        s, w = visit(2 * b + 1, k + 1)
        return r + s, max(v, w)

    return visit(0, 0)


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    from multiprocessing import Pool
    import sys

    with open("chain.json") as f:
        d = json.load(f)
    levels = d["levels"]
    rows = d["rows"]
    assert (
        len(rows) == 14 and len(levels) == 15 and levels[0] == 26 and levels[-1] == 404
    )
    assert all(type(a) is int for a in levels + [b for r in rows for b in r])
    for part in range(4):
        assert half(-A(7) / 10, A(0), part) < A(".25")
        assert half(-A(1) / 10, A(0), part) > A(".27")
    jobs = [
        (j, row, i, sgn, levels[j + i], part)
        for j, row in enumerate(rows)
        for i in (0, 1)
        for sgn in (-1, 1)
        for part in range(4)
    ]
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        result = list(pool.imap_unordered(certify, jobs))
    print(
        len(jobs),
        "sides",
        sum(v for v, k in result),
        "subintervals, max depth",
        max(k for v, k in result),
    )
    print("all signed gaps above 1/250; both launch endpoints certified")


if __name__ == "__main__":
    run()
