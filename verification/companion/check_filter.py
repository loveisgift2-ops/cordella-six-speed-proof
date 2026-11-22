"""Replay the two published F05 controls and R506 example. Run with Python 3.10+."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json


def multiply(a, b):
    result = defaultdict(int)
    for j, x in a.items():
        for k, y in b.items():
            result[j + k] += x * y
    return dict(result)


def squared_filter(A, B, C, denominator):
    # 4*(A*u^2+B*u+C), u=(z+z^-1)/2
    g = {-2: A, -1: 2*B, 0: 2*A + 4*C, 1: 2*B, 2: A}
    return {k: Q(v, 16*denominator) for k, v in multiply(g, g).items()}


def signed_certificate(W, c):
    # Convolve integer coefficients; the constant coefficient alone is required.
    weights = {k: int(92416*x) for k, x in c.items()}
    assert all(Q(weights[k], 92416) == x for k, x in c.items())
    coeffs = {0: 1}
    for w in W:
        coeffs = multiply(coeffs, {k*w: a for k, a in weights.items()})
    return Q(coeffs[0], 92416**len(W)) - Q(1, 5776)


def height(W, t):
    return min(min(w*t % 1, -w*t % 1) for w in W)


def maximum(W):
    # Positive maxima below 1/2 have opposite active slopes: (u+v)t integral.
    # At height 1/2 an individual triangular wave can turn at its own cusp.
    denoms = {a+b for a, b in combinations(W, 2)} | {2*a for a in W}
    return max(height(W, Q(k,d)) for d in denoms for k in range(d))


def run():
    saved = json.loads(Path(__file__).with_name('archived_values.json').read_text(encoding='utf-8-sig'))
    c = squared_filter(50, -75, 27, 23104)
    assert [c[j]*92416 for j in range(5)] == [23316,-19350,10825,-3750,625]
    star = squared_filter(32, -48, 17, 9409)
    assert [star[j]*9409 for j in range(5)] == [2369,-1968,1104,-384,64]
    pos, neg = (10,11,19,200,2001,20003), (1,2,3,5,8,19)
    plus, minus = signed_certificate(pos, c), signed_certificate(neg, c)
    assert str(plus) == saved['filter_positive'] and plus > 0
    assert str(minus) == saved['filter_incomplete'] and minus < 0
    assert height(pos,Q(1,15)) == Q(4,15)
    assert height(neg,Q(3,11)) == maximum(neg) == Q(2,11)
    assert maximum((1,2,129)) == Q(43,130)
    print(f'positive Phi = {plus}\nnegative Phi = {minus}')
    print('controls: f(1/15)=4/15; f(3/11)=M=2/11; fast core M=43/130')


if __name__ == '__main__':
    run()

