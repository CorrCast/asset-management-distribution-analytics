"""Run with Python 3.9+. All figures are per email sent."""
from math import sqrt
from random import Random
from statistics import mean

# Apollo step, sent, opens including bots, replies, interested
rows = [(1,4488,1547,21,0), (2,1927,710,5,0), (3,864,299,2,0),
        (4,244,116,1,0), (5,45,24,0,0)]

def pool(group):
    return tuple(map(sum, zip(*(r[1:] for r in group))))

def wilson(n, k):
    z = 1.96
    p = k/n
    center = p + z*z/(2*n)
    margin = z*sqrt(p*(1-p)/n + z*z/(4*n*n))
    return tuple(1000*x/(1+z*z/n) for x in (center-margin, center+margin))

def main():
    assert all(0 <= i <= r <= n and 0 <= o <= n and n > 0
               for _,n,o,r,i in rows)
    assert pool(rows) == (7568,2696,29,0)
    first, later = pool(rows[:1]), pool(rows[1:])
    assert later == (3080,1149,8,0)
    for label, (n,o,r,i) in [('All',pool(rows)),('First',first),('Later',later)]:
        lo,hi = wilson(n,r)
        print(f'{label}: {r}/{n} = {1000*r/n:.2f} per 1,000 ({lo:.2f} to {hi:.2f})')

    # Independent beta-binomial arms. Sensitivity to three priors.
    for a,b in [(0.5,0.5),(1,1),(1,249)]:
        rng = Random(42)
        def sample(group):
            n,_,r,_ = group
            return rng.betavariate(a+r,b+n-r)
        gaps = sorted(1000*(sample(first)-sample(later)) for _ in range(50000))
        print(f'Beta({a},{b}) P(first > later) {mean(x>0 for x in gaps):.1%}, '
              f'95% gap per 1,000 [{gaps[1250]:.2f}, {gaps[48749]:.2f}]')

    # Illustrative scenarios. No causal or funding attribution.
    for slots in (250,500,1000):
        print(f'{slots} sends shifted: {slots*(21/4488-8/3080):+.2f} expected replies at observed rates')

if __name__ == '__main__':
    main()
