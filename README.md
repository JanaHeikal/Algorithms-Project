#  Design and Analysis of Algorithms: Group Project (2026/2027)

Ain Shams University, Faculty of Engineering, Computer Engineering and Software Systems Program

All eight tasks are implemented in Python, each with its assigned algorithmic technique.



## Team

| Member | Student ID | Tasks |
|---|---|---|
| Malak Hamdi Alkholy| 2300449 | Task 3, Task 4 |
| Jana Sameh Hamed | 2301019| Task 2, Task 5 |
| Abdallah Hesham Nasr | 2300718 | Task 6, Task 7 |
| Khaled Mohamed Hussein | 2301037 | Task 1, Task 8 |

## Tasks and techniques

| Task | Folder | Function | Technique |
|---|---|---|---|
| 1 Coin Removal | `task1_coin_removal/` | `removeCoins(n, coins)` | Greedy |
| 2 Domino Tiling | `task2_domino_tiling/` | `tileDominoes(n, missing1, missing2)` | Brute Force |
| 3 Security Switches | `task3_security_switches/` | `turnOffSwitches(n)` | Decrease and Conquer |
| 4 Point Coloring | `task4_point_coloring/` | `colorPoints(n, points)` | Iterative Improvement |
| 5 King Arthur's Round Table | `task5_king_arthur/` | `seatKnights(n, friends)` | Dynamic Programming |
| 6 Killing Squares | `task6_killing_squares/` | `breakAllSquares(n)` | Dynamic Programming |
| 7 Poisoned Wine | `task7_poisoned_wine/` | `designWineTests(testers)` | Divide and Conquer |
| 8 Colored Tromino Tiling | `task8_colored_tromino/` | `tileTromino(n, missingRow, missingCol)` | Divide and Conquer |

## Repository structure

Each task folder contains:
- the solution file (for example `coin_removal.py`), which also has an independent checker and a test runner at the bottom
- `test_inputs.json`, the test cases for that task

## How to run

Requirements: Python 3.9 or newer. No extra packages are needed.

Open a terminal inside a task folder and run its solution file. It reads that folder's `test_inputs.json`, runs every test case, and prints the input, the output, an independent verification and the running time.

```
cd task1_coin_removal
python coin_removal.py
```

| Task | Command (inside its folder) |
|---|---|
| 1 | `python coin_removal.py` |
| 2 | `python domino_tiling.py` |
| 3 | `python security_switches.py` |
| 4 | `python point_coloring.py` |
| 5 | `python king_arthur.py` |
| 6 | `python killing_squares.py` |
| 7 | `python poisoned_wine.py` |
| 8 | `python colored_tromino.py` |

On Windows, `py` can be used instead of `python`.

## Conventions
- All row and column indices are 0-based.
- Task 1 returns the removal order as a list of coin indices.
- Task 2 returns each domino as a pair of (row, col) cells.
- Task 3: switch 0 is the leftmost switch and switch n-1 is the rightmost.
- Task 7 assumes a result that appears on the feast day (day 35) counts as in time.
- Task 6: the dynamic programming solution always breaks every square of every size, but it is not always the smallest possible set of toothpicks for n >= 4.
