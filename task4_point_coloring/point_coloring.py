import json
import os


def colorPoints(n, points):
    pts = [tuple(p) for p in points]
    m = len(pts)

    partners = [[] for _ in range(m)]
    for axis in (0, 1):
        lines = {}
        for i in range(m):
            lines.setdefault(pts[i][axis], []).append(i)
        for members in lines.values():
            members.sort(key=lambda i: pts[i][1 - axis])
            for k in range(0, len(members) - 1, 2):
                a = members[k]
                b = members[k + 1]
                partners[a].append(b)
                partners[b].append(a)

    color = ['B'] * m

    while True:
        bad = None
        for i in range(m):
            for j in partners[i]:
                if color[i] == color[j]:
                    bad = (i, j)
                    break
            if bad:
                break
        if bad is None:
            break

        u, v = bad
        prev, cur = u, v
        while True:
            nxt = [w for w in partners[cur] if w != prev]
            stop = len(nxt) == 0 or color[cur] == color[nxt[0]]
            color[cur] = 'W' if color[cur] == 'B' else 'B'
            if stop:
                break
            prev, cur = cur, nxt[0]

    return color


def check(points, colors):
    for axis in (0, 1):
        counts = {}
        for p, c in zip(points, colors):
            counts.setdefault(p[axis], [0, 0])
            counts[p[axis]][0 if c == 'B' else 1] += 1
        for b, w in counts.values():
            if abs(b - w) > 1:
                return False
    return True


if __name__ == "__main__":
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_inputs.json")
    with open(path) as f:
        cases = json.load(f)["cases"]
    for case in cases:
        pts = [tuple(p) for p in case["points"]]
        colors = colorPoints(len(pts), pts)
        shown = "".join(colors)
        if len(shown) > 40:
            shown = shown[:40] + "..."
        print(f"{case['name']}: n={len(pts)} colors={shown} -> {'PASS' if check(pts, colors) else 'FAIL'}")
