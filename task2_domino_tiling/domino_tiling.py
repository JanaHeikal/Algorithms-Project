"""
Task 2 - Domino Tiling           Technique: BRUTE FORCE (exhaustive search with backtracking)

n x n board (2 <= n <= 8), two missing squares, zero-based (row, col).

Brute force = generate candidate placements systematically and test them:
  * find the first empty square in row-major order (it MUST be covered by some domino,
    and its left/up neighbours are already filled, so only RIGHT or DOWN are possible);
  * try both placements; recurse; undo (backtrack) if the recursion fails.
Every possible tiling is therefore examined (until one is found), nothing is skipped.

Quick necessary conditions (checked first, they only save time):
  * n*n - 2 must be even (every domino covers 2 squares), so odd n is impossible;
  * a domino always covers one black and one white square, so the two missing squares
    must have opposite colours ((r+c) parity).
When both hold, the exhaustive search PRODUCES a tiling (for even n one always exists -
Gomory's theorem - but the program does not rely on that: it really searches).

Time: worst case exponential (every tiling of the board is a candidate); space O(n^2).
"""
import sys

sys.setrecursionlimit(10000)


def tileDominoes(n, missing1, missing2):
    if not (2 <= n <= 8):
        raise ValueError("n must satisfy 2 <= n <= 8")
    if missing1 == missing2:
        return False, []
    for (r, c) in (missing1, missing2):
        if not (0 <= r < n and 0 <= c < n):
            raise ValueError("missing square out of range")
    if (n * n - 2) % 2 == 1:
        return False, []                      # odd number of squares left -> impossible
    if (missing1[0] + missing1[1]) % 2 == (missing2[0] + missing2[1]) % 2:
        return False, []                      # colour counts differ -> impossible

    filled = [[False] * n for _ in range(n)]
    filled[missing1[0]][missing1[1]] = True
    filled[missing2[0]][missing2[1]] = True
    placed = []

    def solve(pos):
        # skip filled cells
        while pos < n * n and filled[pos // n][pos % n]:
            pos += 1
        if pos == n * n:
            return True                       # every square covered
        r, c = divmod(pos, n)
        # try horizontal domino
        if c + 1 < n and not filled[r][c + 1]:
            filled[r][c] = filled[r][c + 1] = True
            placed.append(((r, c), (r, c + 1)))
            if solve(pos + 1):
                return True
            placed.pop()
            filled[r][c] = filled[r][c + 1] = False
        # try vertical domino
        if r + 1 < n and not filled[r + 1][c]:
            filled[r][c] = filled[r + 1][c] = True
            placed.append(((r, c), (r + 1, c)))
            if solve(pos + 1):
                return True
            placed.pop()
            filled[r][c] = filled[r + 1][c] = False
        return False

    if solve(0):
        return True, list(placed)
    return False, []


def verify(n, m1, m2, dominoes):
    seen = {m1, m2}
    for a, b in dominoes:
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != 1:
            return False
        for cell in (a, b):
            if cell in seen or not (0 <= cell[0] < n and 0 <= cell[1] < n):
                return False
            seen.add(cell)
    return len(seen) == n * n


# ----------------------------------------------------------------------------------------
# Test cases: run this file directly (python domino_tiling.py) to run every case in test_inputs.json
# ----------------------------------------------------------------------------------------
import json
import os
import time


def load():
    here = os.path.dirname(os.path.abspath(__file__))
    return json.load(open(os.path.join(here, "test_inputs.json")))


def short(x, limit=300):
    s = str(x)
    return s if len(s) <= limit else s[:limit] + f"... ({len(x)} items)"


def banner(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def run_test_cases():
    banner("TASK 2 - Domino Tiling (Brute Force)")
    for i, c in enumerate(load(), 1):
        n, m1, m2 = c["n"], tuple(c["missing1"]), tuple(c["missing2"])
        t = time.perf_counter(); ok, d = tileDominoes(n, m1, m2); dt = time.perf_counter() - t
        print(f"Test {i}: n={n} missing={m1},{m2}")
        print(f"   possible={ok}  dominoes={short(d)}  verified={verify(n, m1, m2, d) if ok else 'n/a'}  ({dt*1e3:.3f} ms)")
        if ok:
            g = [['.'] * n for _ in range(n)]
            for k, (a, b) in enumerate(d):
                ch = chr(ord('a') + k % 26)
                g[a[0]][a[1]] = g[b[0]][b[1]] = ch
            g[m1[0]][m1[1]] = g[m2[0]][m2[1]] = 'X'
            print("\n".join("   " + " ".join(r) for r in g))


if __name__ == "__main__":
    run_test_cases()
