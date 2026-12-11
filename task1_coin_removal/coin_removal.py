
from collections import deque


def removeCoins(n, coins):
    """Returns (possible, flips). flips = indices in the order the coins are removed."""
    if n == 0:
        return True, []
    need = [0 if coins[i] == 'H' else 1 for i in range(n)]   # required parity of in(i)
    # first[i] = True  means edge (i, i+1) is oriented  i+1 removed FIRST (flips coin i)
    # i.e. it contributes 1 to in(i) ; otherwise it contributes 1 to in(i+1).
    left_in = [0] * n          # contribution of the edge on the left side of coin i to in(i)
    edge_first = []            # edge_first[i]: which endpoint of edge (i,i+1) is removed first
    for i in range(n - 1):
        # in(i) = left_in[i] + (edge i points into i ? 1 : 0)
        into_i = (need[i] - left_in[i]) % 2          # greedy forced choice
        if into_i:                                    # i+1 goes first, i is flipped
            edge_first.append(i + 1)
        else:                                         # i goes first, i+1 is flipped
            edge_first.append(i)
            left_in[i + 1] = 1
    if left_in[n - 1] % 2 != need[n - 1]:            # last coin: nothing left to choose
        return False, []

    # topological order: u must be removed before v for every edge "u first"
    succ = [[] for _ in range(n)]
    indeg = [0] * n
    for i, first in enumerate(edge_first):
        other = i + 1 if first == i else i
        succ[first].append(other)
        indeg[other] += 1
    queue = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in succ[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    return True, order


def simulate(n, coins, flips):
    """Independent checker: replays the sequence and verifies every rule."""
    state = list(coins)
    alive = [True] * n
    for i in flips:
        if not alive[i] or state[i] != 'H':
            return False
        alive[i] = False
        for j in (i - 1, i + 1):
            if 0 <= j < n and alive[j]:
                state[j] = 'T' if state[j] == 'H' else 'H'
    return not any(alive)



# Test cases: run this file directly (python coin_removal.py) to run every case in test_inputs.json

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
    banner("TASK 1 - Coin Removal (Greedy)")
    for i, c in enumerate(load(), 1):
        coins = list(c["coins"]); n = len(coins)
        t = time.perf_counter(); ok, seq = removeCoins(n, coins); dt = time.perf_counter() - t
        print(f"Test {i}: coins={c['coins']}  heads={coins.count('H')}")
        print(f"   possible={ok}  removal order (0-based)={seq}  verified={simulate(n, coins, seq) if ok else 'n/a'}  ({dt*1e3:.3f} ms)")


if __name__ == "__main__":
    run_test_cases()
