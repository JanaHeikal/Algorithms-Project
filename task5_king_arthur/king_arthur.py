"""
Task 5 - King Arthur's Round Table     Technique: DYNAMIC PROGRAMMING

Seat n > 2 knights around a circle so that neighbours are friends.  Each knight is friends
with at least n/2 knights (Dirac's condition), which guarantees a seating exists - but the
algorithm below does not need that fact: it is the classic Held-Karp style DP for a
Hamiltonian cycle in the "friendship graph".

State:   dp[mask] = bitset of knights v such that there is a path that
         starts at knight 0, visits EXACTLY the knights in `mask`, and ends at v,
         using only friend-to-friend steps.
Base:    dp[{0}] = {0}
Recurrence (add knight w not in mask, w must be a friend of the current end):
         w in dp[mask | {w}]   if   dp[mask] & friends(w) != 0
Answer:  a cycle exists iff some v in dp[full] is a friend of knight 0.
Rebuild: walk backwards from v, each time picking a predecessor u in dp[mask without v]
         who is a friend of v.

Subproblems 2^(n-1), work per subproblem O(n) bit operations
   Time  O(n * 2^n)  (O(n^2 * 2^n) with an adjacency matrix and no bitsets)
   Space O(2^n)
So it is intended for roughly n <= 20 (the lecture-sized instances).
"""


def seatKnights(n, friends):
    """friends[i][j] True if knights i and j are friends (symmetric).
    Returns a list of knights in circular order, or [] if no valid seating exists."""
    if n <= 2:
        raise ValueError("n must be > 2")
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and friends[i][j]:
                adj[i] |= 1 << j
    full = (1 << n) - 1
    dp = [0] * (1 << n)
    dp[1] = 1                                   # only knight 0, ending at knight 0
    for mask in range(1, 1 << n, 2):            # masks that contain knight 0
        ends = dp[mask]
        if not ends:
            continue
        for w in range(1, n):
            bit = 1 << w
            if not mask & bit and ends & adj[w]:
                dp[mask | bit] |= bit
    closing = dp[full] & adj[0]
    if not closing:
        return []
    # reconstruct
    v = (closing & -closing).bit_length() - 1
    order, mask = [v], full
    while mask != 1:
        prev_mask = mask ^ (1 << v)
        cand = dp[prev_mask] & adj[v]
        u = (cand & -cand).bit_length() - 1
        order.append(u)
        mask, v = prev_mask, u
    order.reverse()                             # starts at knight 0
    return order


def check(n, friends, seating):
    return (sorted(seating) == list(range(n)) and
            all(friends[seating[i]][seating[(i + 1) % n]] for i in range(n)))


# ----------------------------------------------------------------------------------------
# Test cases: run this file directly (python king_arthur.py) to run every case in test_inputs.json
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
    banner("TASK 5 - King Arthur's Round Table (Dynamic Programming)")
    for i, c in enumerate(load(), 1):
        n = c["n"]; f = [[ch == '1' for ch in row] for row in c["friends"]]
        t = time.perf_counter(); s = seatKnights(n, f); dt = time.perf_counter() - t
        print(f"Test {i}: n={n}  min friends per knight={min(sum(r) for r in f)}")
        print(f"   seating={s}  valid={check(n, f, s) if s else 'none'}  ({dt*1e3:.3f} ms)")


if __name__ == "__main__":
    run_test_cases()
