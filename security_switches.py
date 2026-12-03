import json
import os


def turnOffSwitches(n):
    if n <= 0:
        return 0, []
    memo = {}

    def solve(i):
        if i >= n:
            return []
        if i == n - 1:
            return [n - 1]
        if i in memo:
            return memo[i]
        a = solve(i + 2)
        result = a + [i] + a[::-1] + solve(i + 1)
        memo[i] = result
        return result

    toggles = solve(0)
    return len(toggles), toggles


def check(n, toggles):
    state = [1] * n
    for i in toggles:
        if i != n - 1 and not (state[i + 1] == 1 and not any(state[i + 2:])):
            return False
        state[i] = 1 - state[i]
    return not any(state)


if __name__ == "__main__":
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_inputs.json")
    with open(path) as f:
        cases = json.load(f)["cases"]
    for case in cases:
        n = case["n"]
        moves, toggles = turnOffSwitches(n)
        shown = toggles if len(toggles) <= 30 else toggles[:15] + ["..."]
        print(f"n={n} moves={moves} toggles={shown} -> {'PASS' if check(n, toggles) else 'FAIL'}")
