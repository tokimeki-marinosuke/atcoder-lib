"""標準ライブラリだけで目録の再現性と、掲載した教材のコードを検査する。"""
from bisect import bisect_left, bisect_right
from contextlib import redirect_stdout
from dataclasses import replace
import io
import itertools
import json
from pathlib import Path
import random
import re
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import catalog
from library.operations import OPERATIONS
sys.path.pop(0)


def execute(source, data=""):
    output = io.StringIO()
    variables = {"__name__": "__main__"}
    with patch.object(sys, "stdin", io.StringIO(data)), redirect_stdout(output):
        exec(source, variables)
    return output.getvalue().removesuffix("\n"), variables


def snippets(path):
    return re.findall(r"```python\n(.*?)```", catalog.read(path), re.S)


class CatalogTests(unittest.TestCase):
    def test_regenerate_and_validate(self):
        with redirect_stdout(io.StringIO()):
            docs, data = catalog.generate(check=True)
            self.assertEqual((docs, data), catalog.generate(check=True))
        records = json.loads(data)
        by_id = {row["id"]: row for row in records}
        ids = {item["id"] for item in records}
        for legacy in catalog.LEGACY:
            self.assertIn(legacy["path"], docs)
        self.assertTrue({"abc489-c", "abc489-d", "abc488-d", "abc484-c", "abc484-d",
                         "prediction-c", "prediction-d", "paiza-work", "abc240-c"} <= ids)
        for item in records:
            self.assertTrue(all(item[k] for k in ("title", "url", "time", "summary")))
            self.assertNotIn("problem.md", item["url"])
            if item["source"] == "自作・非公式":
                self.assertFalse(item["original"])
                self.assertFalse(item["review"])
            if item["review"]:
                self.assertEqual(by_id[item["review"]]["kind"], "振り返り")
        self.assertFalse(any(name.startswith("solutions/") for name in docs))

    def test_bad_entries(self):
        valid = catalog.PROBLEMS[0]
        for bad in ([valid, valid], [replace(valid, primary=-1)], [replace(valid, primary=8)],
                    [replace(valid, summary="")], [replace(valid, related=["missing"])]):
            with self.assertRaises(ValueError):
                catalog.validate(bad)

    def test_python_examples(self):
        for op in OPERATIONS:
            with self.subTest(name=op.entry.title):
                path, anchor = op.entry.path.split("#")
                section = catalog.read(path).split(f'<a id="{anchor}"></a>')[1].split("\n## ")[1]
                code = re.search(r"```python\n(.*?)```", section, re.S)[1]
                expected = re.search(r"実行結果\n\n```text\n(.*?)\n```", section, re.S)[1]
                self.assertEqual(execute(code, op.stdin)[0], expected)

    def test_bisect_boundaries(self):
        self.assertEqual(bisect_right([1, 3, 5, 5, 5, 7, 9], 5, 3, 6), 5)
        for size in range(6):
            for a in itertools.combinations_with_replacement([1, 2, 4], size):
                for lo in range(size+1):
                    for hi in range(lo, size+1):
                        for x in range(6):
                            l = bisect_left(a, x, lo, hi)
                            r = bisect_right(a, x, lo, hi)
                            part = a[lo:hi]
                            self.assertEqual((l-lo, r-lo, hi-l, hi-r, r-l), (
                                sum(y < x for y in part), sum(y <= x for y in part),
                                sum(y >= x for y in part), sum(y > x for y in part),
                                sum(y == x for y in part)))
                            self.assertEqual(l < hi and a[l] == x, x in part)
                            for upper in range(x, 6):
                                self.assertEqual(bisect_right(a, upper, lo, hi)-l,
                                                 sum(x <= y <= upper for y in part))
                                self.assertEqual(bisect_left(a, upper, lo, hi)-l,
                                                 sum(x <= y < upper for y in part))

    def test_dp_and_brute(self):
        code = snippets("learning-notes/dp-practice.md")
        examples = [execute(block) for block in code]
        self.assertEqual([out for out, _ in examples], [
            "True", "True", "2", "4", "True", "4", "4\n6", "5", "17",
            "[4, 1]", "True", "3", "2", "9", "5"])
        reachable = examples[1][1]["reachable"]
        for n in range(4):
            for choices in itertools.product(list(itertools.product(range(3), repeat=2)), repeat=n):
                brute = {sum(route) for route in itertools.product(*choices)}
                for target in range(8):
                    self.assertEqual(reachable(choices, target), target in brute)
        self.assertFalse(reachable([(2, 4), (4, 6)], 4))

    def test_basics(self):
        outputs = [execute(block)[0] for block in snippets("learning-notes/basics.md")]
        self.assertEqual(outputs, ["3", "3 8\n2 4", "-2\n[-2, -2]", "2", "2",
                                   "2\n2 2 2 [0, 2]", "7\n7", "[0, 1, 2, 1] [0, 1, 2, 1]",
                                   "2\n2", "False\nTrue", "2\n2", "True 2", "True\nTrue", "3\n3"])
        self.assertEqual(execute(snippets("contests/paiza-scheduling.md")[0])[0], "2")
        self.assertEqual(execute(snippets("contests/ABC489-C.md")[0])[0], "2\n1\n0\n3")
        self.assertEqual(execute(snippets("contests/ABC489-D.md")[0])[0], "2")

    def test_rooms(self):
        move, final = snippets("contests/ABC488-D.md")
        self.assertEqual(execute(move)[0], "2")
        rng = random.Random(488)
        for _ in range(300):
            n = rng.randint(2, 10)
            p = [rng.randrange(n) for _ in range(n)]
            merged = set()
            pos = list(range(n))
            for _ in range(2*n):
                pos = [p[x] for x in pos]
                merged.update((i, j) for i in range(n) for j in range(i) if pos[i] == pos[j])
            data = f"{n}\n" + " ".join(str(x+1) for x in p) + "\n"
            self.assertEqual(int(execute(final, data)[0]), len(merged))

    def test_markdown_offline(self):
        for term, path in [("会議", "ABC489-C.md"), ("ぐるぐる", "ABC488-D.md"),
                           ("辞書", "dict.md#py-dict"), ("bisect_right", "bisect.md#py-bisect-right")]:
            self.assertTrue(any(term in line and path in line and "O(" in line
                                for page in ["problems", "python"]
                                for line in catalog.read(f"catalog/{page}.md").splitlines()))
