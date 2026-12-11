"""Official samples and independent small-input comparisons for ABC487."""

from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from stress_abc487_b import BOUNDARIES, reference
from stress_runner import random_cases, run_cases

ROOT = Path(__file__).resolve().parents[1] / "solutions/abc487"


def run_code(code, data):
    output = StringIO()
    with patch.object(sys, "stdin", StringIO(data)), redirect_stdout(output):
        try:
            exec(code, {"__name__": "__main__"})
        except SystemExit as exc:
            if exc.code not in (None, 0):
                raise
    return int(output.getvalue())


def simple_path_answer(grid):
    size = len(grid)
    goal = (size - 1, size - 1)

    def walk(y, x, seen):
        if (y, x) == goal:
            return len(seen)
        best = size * size + 1
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if not (0 <= ny < size and 0 <= nx < size) or (ny, nx) in seen:
                continue
            difference = grid[ny][nx] - grid[y][x]
            if difference * (-1 if len(seen) % 2 else 1) > 0:
                best = min(best, walk(ny, nx, seen | {(ny, nx)}))
        return best

    result = walk(0, 0, {(0, 0)})
    return result if result <= size * size else -1


def repeated_nines_answer(a, b, k):
    positions = {}
    matches = []
    ra = rb = digits = 0
    while (ra, rb) not in positions:
        positions[ra, rb] = digits
        if digits and ra == 0 and rb != 0:
            matches.append(digits)
        ra = (ra * 10 + 9) % a
        rb = (rb * 10 + 9) % b
        digits += 1

    cycle_start = positions[ra, rb]
    if k <= len(matches):
        length = matches[k - 1]
    else:
        cycle = [length for length in matches if length >= cycle_start]
        if not cycle:
            return -1
        rounds, offset = divmod(k - len(matches) - 1, len(cycle))
        length = cycle[offset] + (rounds + 1) * (digits - cycle_start)
    return int("9" * length) % 998244353


class ABC487Test(unittest.TestCase):
    def test_official_samples(self):
        for problem, filename, count in (
            ("b", "main.py", 2), ("b", "accepted.py", 2),
            ("c", "main.py", 2), ("e", "main.py", 4),
        ):
            for i in range(1, count + 1):
                with self.subTest(problem=problem, filename=filename, sample=i):
                    sample = ROOT / problem / "test" / f"sample-{i}"
                    run_cases(
                        ROOT / problem / filename,
                        lambda _: sample.with_suffix(".out").read_text(encoding="ascii").strip(),
                        [sample.with_suffix(".in").read_text(encoding="ascii")],
                        seed=None, timeout=2,
                    )

    def test_b_all_legal_inputs(self):
        for a, b, answer in BOUNDARIES:
            self.assertEqual(reference(f"{a} {b}"), answer)
        for name in ("main.py", "accepted.py"):
            path = ROOT / "b" / name
            code = compile(path.read_bytes(), str(path), "exec")
            for a, b in product(range(1, 101), repeat=2):
                data = f"{a} {b}\n"
                self.assertEqual(run_code(code, data), reference(data), (name, a, b))

    def test_c_small_grids(self):
        path = ROOT / "c/main.py"
        code = compile(path.read_bytes(), str(path), "exec")
        grids = [[[1]], [[1_000_000, 1], [1, 1_000_000]]]

        def generate(rng):
            size = rng.randint(1, 4)
            return [[rng.randint(1, 5) for _ in range(size)] for _ in range(size)]

        grids.extend(random_cases(generate, seed=487, count=200))
        for grid in grids:
            data = f"{len(grid)}\n" + "\n".join(" ".join(map(str, row)) for row in grid)
            self.assertEqual(run_code(code, data), simple_path_answer(grid), grid)

    def test_e_small_moduli(self):
        path = ROOT / "e/main.py"
        code = compile(path.read_bytes(), str(path), "exec")
        for a, b, k in product(range(2, 21), range(2, 21), (1, 2, 7, 20)):
            actual = run_code(code, f"{a} {b} {k}\n")
            self.assertEqual(actual, repeated_nines_answer(a, b, k), (a, b, k))

    def test_large_inputs(self):
        size = 500
        rows = ("2 1 " * (size // 2), "1 2 " * (size // 2))
        grid = "\n".join(rows[y % 2].rstrip() for y in range(size))
        run_cases(ROOT / "c/main.py", lambda _: 2 * size - 1,
                  [f"{size}\n{grid}\n"], seed=None, timeout=5)

        # The periods 999982 and 333326 are coprime after division by 2.
        # Thus every 166663rd multiple of the first period is excluded.
        k = 10**12
        digits = 999982 * (k + (k - 1) // 166662)
        expected = (pow(10, digits, 998244353) - 1) % 998244353
        run_cases(ROOT / "e/main.py", lambda _: expected,
                  [f"999983 999979 {k}\n"], seed=None, timeout=5)

    def test_runner_reports_wa_and_timeout(self):
        with tempfile.TemporaryDirectory() as directory:
            program = Path(directory) / "candidate.py"
            program.write_text("print(2)\n", encoding="ascii")
            with self.assertRaisesRegex(AssertionError, r"(?s)\[WA\].*seed=487.*10 5.*Expected:\n1.*Actual:\n2"):
                run_cases(program, reference, ["10 5\n"], seed=487, timeout=2)
            program.write_text("while True:\n    pass\n", encoding="ascii")
            with self.assertRaisesRegex(AssertionError, r"\[TLE\]"):
                run_cases(program, reference, ["10 5\n"], seed=487, timeout=0.2)


if __name__ == "__main__":
    unittest.main()
