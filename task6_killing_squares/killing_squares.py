import json, os

def ring(m):
    e = set()
    for c in range(1, m, 2):
        e.add(('V', 0, c))
        e.add(('V', m - 1, c))
    for r in range(2, m - 1, 2):
        e.add(('H', r, 0))
        e.add(('H', r, m - 1))
    e.discard(('H', 2, 0))
    e.add(('V', 1, 0))
    return e

def strip(n):
    e = {('H', r, n - 1) for r in range(1, n - 1, 2)}
    e |= {('V', n - 1, c) for c in [1, 2] + list(range(4, n, 2))}
    return e

def breakAllSquares(n):
    dp, parent = [0] * (n + 2), [0] * (n + 2)
    dp[1] = 1
    for i in range(2, n + 1):
        if i == 2:
            dp[i], parent[i] = 3, 0
        elif i % 2 == 0:
            dp[i], parent[i] = dp[i - 2] + 2 * i - 2, i - 2
        else:
            dp[i], parent[i] = dp[i - 1] + i, i - 1
    sticks, i, off = set(), n, 0
    while i > 0:
        layer = {('H', 0, 0)} if i == 1 else ring(i) if i % 2 == 0 else strip(i)
        sticks |= {(t, r + off, c + off) for t, r, c in layer}
        if i % 2 == 0:
            off += 1
        i = parent[i]
    return sorted((2 * r, 2 * c + 1) if t == 'H' else (2 * r + 1, 2 * c) for t, r, c in sticks)

def check(n, removed):
    gone = set(removed)
    for k in range(1, n + 1):
        for r in range(n - k + 1):
            for c in range(n - k + 1):
                sides = [(2 * r, 2 * (c + j) + 1) for j in range(k)] + [(2 * (r + k), 2 * (c + j) + 1) for j in range(k)] \
                      + [(2 * (r + j) + 1, 2 * c) for j in range(k)] + [(2 * (r + j) + 1, 2 * (c + k)) for j in range(k)]
                if not any(s in gone for s in sides):
                    return False
    return len(gone) == len(removed)

if __name__ == '__main__':
    cases = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_inputs.json')))
    failed = 0
    for case in cases:
        n, want = case['n'], case['expected_count']
        res = breakAllSquares(n)
        good = check(n, res) and len(res) == want
        failed += not good
        print(f"n={n} removed={len(res)} expected={want} {'PASS' if good else 'FAIL'}")
    print('ALL PASSED' if not failed else f'{failed} FAILED')