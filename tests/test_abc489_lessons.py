"""教材を直接実行する。solutions の途中の解答・取得済みファイルには依存しない。"""
import io
import itertools
import random
import re
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def article(letter):
    page = (ROOT / f"contests/ABC489-{letter}.md").read_text(encoding="utf-8")
    final = page.split("## 完成コード\n")[1]
    source = re.search(r"```python\n(.*?)```", final, re.S)[1]
    samples = re.findall(r"### (?:入|出)力例 \d+\s*```text\n(.*?)```", final, re.S)
    return compile(source, f"ABC489-{letter}.md", "exec"), list(zip(samples[::2], samples[1::2]))


C, C_CASES = article("C")
D, D_CASES = article("D")


def run(code, data):
    output = io.StringIO()
    with patch.object(sys, "stdin", io.StringIO(data)), redirect_stdout(output):
        exec(code, {"__name__": "__main__"})
    return output.getvalue()


def rooms_result(rooms, questions):
    data = f"{len(rooms)} {len(questions)}\n" + "".join(
        f"{x} {y}\n" for x, y in rooms + questions)
    return list(map(int, run(C, data).split()))


def gifts_result(a):
    return int(run(D, f"{len(a)}\n" + " ".join(map(str, a)) + "\n"))


def brute(a):
    best = 0
    for choice in itertools.product((0, 1), repeat=len(a)):
        taken = {x if bit else i for i, (bit, x) in enumerate(zip(choice, a), 1)}
        if len(taken) == len(a):
            best = max(best, sum(choice))
    return best


class Lessons(unittest.TestCase):
    def test_samples(self):
        self.assertEqual([ans for _, ans in C_CASES + D_CASES],
                         ["2\n1\n0\n3\n", "1\n2\n0\n2\n", "3\n", "2\n", "5\n"])
        for code, cases in [(C, C_CASES), (D, D_CASES)]:
            for data, expected in cases:
                self.assertEqual(run(code, data), expected)

    def compare_rooms(self, rooms, questions):
        expected = [sum(max(l, s) >= min(r, e) for l, r in rooms) for s, e in questions]
        self.assertEqual(rooms_result(rooms, questions), expected)

    def test_rooms(self):
        intervals = list(itertools.combinations(range(5), 2))
        for rooms in itertools.product(intervals, repeat=3):
            self.compare_rooms(list(rooms), intervals)
        self.compare_rooms([(1, 100)] * 5, [(3, 7)] * 2 + [(0, 1), (100, 102)])
        rng = random.Random(489)
        for _ in range(300):
            data = [sorted(rng.sample(range(25), 2)) for _ in range(22)]
            rng.shuffle(data)
            self.compare_rooms(data[:12], data[12:])

    def test_gifts(self):
        for n in range(2, 6):
            choices = [[j for j in range(1, n + 1) if j != i] for i in range(1, n + 1)]
            for a in itertools.product(*choices):
                self.assertEqual(gifts_result(a), brute(a), a)
        rng = random.Random(489)
        for _ in range(300):
            n = rng.randint(2, 9)
            a = [(i + rng.randrange(1, n)) % n + 1 for i in range(n)]
            self.assertEqual(gifts_result(a), brute(a), a)
        self.assertEqual(gifts_result([2, 1, 4, 3, 6, 5]), 6)
        self.assertEqual(gifts_result([2, 1] + [1] * 1000), 2)

    def test_limits(self):
        n = 200_000
        self.assertEqual(gifts_result([2, 1] + list(range(2, n))), 2)
        self.assertEqual(rooms_result([(2, 4), (0, 1)] * (n // 2),
                                      [(1, 2), (0, 4)] * (n // 2)), [n, 0] * (n // 2))
