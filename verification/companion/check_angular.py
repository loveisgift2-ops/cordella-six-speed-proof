"""Exact spatial moments; rational complex pairs are in (real, imaginary) order."""
from fractions import Fraction as Q


def product(z, w):
    a,b=z
    c,d=w
    return a*c-b*d, a*d+b*c


def moments(limit):
    z = [(1,0),(0,1),(Q(-3,5),Q(-4,5))]
    power = [(1,0)]*len(z)
    weights = [Q(3,12),Q(4,12),Q(5,12)]
    for k in range(limit+1):
        yield k, tuple(sum(a*v[d] for a,v in zip(weights,power)) for d in (0,1))
        power = [product(v,x) for v,x in zip(power,z)]


if __name__ == '__main__':
    h = dict(moments(64))
    assert h[0] == (1,0) and h[1] == (0,0)
    assert h[2] == (Q(-1,5),Q(2,5)) and all(h[k] != (0,0) for k in range(2,65))
    print('h0=1; h1=0; h2=(-1+2i)/5; no further zeros through k=64.')
    print('Negative orders are conjugates. The paper proves the all-integer claim.')

