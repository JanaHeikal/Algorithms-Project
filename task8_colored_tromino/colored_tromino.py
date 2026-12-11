"""
Task 8 - Colored Tromino Tiling          Technique: DIVIDE AND CONQUER

Board 2^n x 2^n, one missing square (missingRow, missingCol), 0-based.
Tile everything else with L-trominoes, colours 0,1,2, edge-sharing trominoes differ in colour.

DIVIDE    cut the board into 4 quadrants of side 2^(n-1).
          Put ONE tromino on the three centre cells that are NOT in the quadrant with the
          missing square.  Now every quadrant has exactly one "missing" square (the real
          hole, or the centre cell covered by the centre tromino).
CONQUER   tile the 4 quadrants recursively (each returns a valid 3-coloured tiling).
          Base case: 2x2 board -> one tromino (colour 0).
COMBINE   the four sub-tilings are individually properly coloured, and permuting the three
          colours inside a quadrant keeps it properly coloured.  So choose
              a colour permutation for each quadrant (6 choices each, the first one fixed)
              and a colour for the centre tromino (3 choices)
          such that no two trominoes that touch across the quadrant borders (or touch the
          centre tromino) share a colour.  Only the constraints that actually occur
          (group, colour, group, colour) are collected, then at most 6*6*6*3 = 648 candidate
          combinations are tried.  (A valid choice was found for every hole position that was
          tested exhaustively for boards up to 16x16 and sampled up to 128x128.)

Recurrence  T(n) = 4 T(n-1) + O(2^n)   (the combine only inspects the two centre lines)
            -> Theta(4^n) = Theta(N^2) for an N x N board: linear in the number of squares.
Space       O(4^n) for the board / output; recursion depth n.
"""
import itertools
from dataclasses import dataclass
from typing import List, Tuple

_PERMS = list(itertools.permutations(range(3)))


@dataclass
class Tromino:
    cells: List[Tuple[int, int]]      # the three (row, col) squares
    color: int                        # 0, 1 or 2


def tileTromino(n, missingRow, missingCol):
    size = 2 ** n
    if not (0 <= missingRow < size and 0 <= missingCol < size):
        raise ValueError("missing square outside the board")
    owner = [[-1] * size for _ in range(size)]       # tromino id covering each square
    trominoes: List[Tromino] = []

    def new_tromino(cells):
        trominoes.append(Tromino(list(cells), 0))
        t = len(trominoes) - 1
        for r, c in cells:
            owner[r][c] = t
        return t

    def solve(top, left, sz, hr, hc):
        """Tile the sz x sz region at (top,left) whose single missing square is (hr,hc).
        Returns the ids of all trominoes placed inside the region."""
        if sz == 2:                                                   # BASE CASE
            cells = [(top + i, left + j) for i in (0, 1) for j in (0, 1)
                     if (top + i, left + j) != (hr, hc)]
            return [new_tromino(cells)]
        half = sz // 2
        mr, mc = top + half, left + half
        center = [(mr - 1, mc - 1), (mr - 1, mc), (mr, mc - 1), (mr, mc)]   # NW, NE, SW, SE
        quads = [(top, left), (top, mc), (mr, left), (mr, mc)]
        q = next(i for i, (qt, ql) in enumerate(quads)
                 if qt <= hr < qt + half and ql <= hc < ql + half)
        # DIVIDE: centre tromino on the three centre cells outside the hole's quadrant
        ct = new_tromino([center[i] for i in range(4) if i != q])
        # CONQUER: each quadrant now has exactly one missing square
        groups = []
        for i, (qt, ql) in enumerate(quads):
            h = (hr, hc) if i == q else center[i]
            groups.append(solve(qt, ql, half, h[0], h[1]))
        # COMBINE: find colour permutations so that touching trominoes differ
        group_of = {t: gi for gi, g in enumerate(groups) for t in g}
        group_of[ct] = 4
        pairs = set()

        def add(cell_a, cell_b):
            a, b = owner[cell_a[0]][cell_a[1]], owner[cell_b[0]][cell_b[1]]
            if a != b and a in group_of and b in group_of and group_of[a] != group_of[b]:
                pairs.add((group_of[a], trominoes[a].color, group_of[b], trominoes[b].color))

        for r in range(top, top + sz):                    # across the vertical middle line
            add((r, mc - 1), (r, mc))
        for c in range(left, left + sz):                  # across the horizontal middle line
            add((mr - 1, c), (mr, c))
        for r, c in trominoes[ct].cells:                  # centre tromino with its neighbours
            for r2, c2 in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if top <= r2 < top + sz and left <= c2 < left + sz:
                    add((r, c), (r2, c2))
        chosen = None
        for p1, p2, p3 in itertools.product(_PERMS, repeat=3):
            perms = [_PERMS[0], p1, p2, p3]
            for cc in range(3):
                if all((cc if ga == 4 else perms[ga][ca]) != (cc if gb == 4 else perms[gb][cb])
                       for ga, ca, gb, cb in pairs):
                    chosen = (perms, cc)
                    break
            if chosen:
                break
        if chosen is None:                                # never observed in testing
            raise RuntimeError("no colour combination found")
        perms, cc = chosen
        for gi, g in enumerate(groups):
            for t in g:
                trominoes[t].color = perms[gi][trominoes[t].color]
        trominoes[ct].color = cc
        return [t for g in groups for t in g] + [ct]

    solve(0, 0, size, missingRow, missingCol)
    return trominoes


def verify(n, missingRow, missingCol, tiles):
    """Independent checker: exact cover, L-shape, colours in {0,1,2}, no equal-colour neighbours."""
    size = 2 ** n
    owner = {}
    for idx, t in enumerate(tiles):
        if len(t.cells) != 3 or t.color not in (0, 1, 2):
            return False
        rs, cs = {r for r, _ in t.cells}, {c for _, c in t.cells}
        if len(rs) != 2 or len(cs) != 2:                 # the 3 cells must fit a 2x2 box
            return False
        for cell in t.cells:
            if cell in owner or cell == (missingRow, missingCol):
                return False
            if not (0 <= cell[0] < size and 0 <= cell[1] < size):
                return False
            owner[cell] = idx
    if len(owner) != size * size - 1:
        return False
    for (r, c), a in owner.items():
        for r2, c2 in ((r + 1, c), (r, c + 1)):
            b = owner.get((r2, c2))
            if b is not None and a != b and tiles[a].color == tiles[b].color:
                return False
    return True


def render(n, tiles, missingRow, missingCol):
    """ASCII picture: letters A/B/C = colours, X = missing square."""
    size = 2 ** n
    g = [['.'] * size for _ in range(size)]
    for t in tiles:
        for r, c in t.cells:
            g[r][c] = 'ABC'[t.color]
    g[missingRow][missingCol] = 'X'
    return '\n'.join(' '.join(row) for row in g)


# ----------------------------------------------------------------------------------------
# Test cases: run this file directly (python colored_tromino.py) to run every case in test_inputs.json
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
    banner("TASK 8 - Colored Tromino Tiling (Divide and Conquer)")
    for i, c in enumerate(load(), 1):
        n, r, cc = c["n"], c["missingRow"], c["missingCol"]
        t = time.perf_counter(); tiles = tileTromino(n, r, cc); dt = time.perf_counter() - t
        print(f"Test {i}: board {2**n}x{2**n} missing=({r},{cc})  trominoes={len(tiles)}  valid={verify(n, r, cc, tiles)}  ({dt*1e3:.3f} ms)")
        print("\n".join("   " + line for line in render(n, tiles, r, cc).split("\n")))


if __name__ == "__main__":
    run_test_cases()
