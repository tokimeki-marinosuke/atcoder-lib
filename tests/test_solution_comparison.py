import unittest

from scripts.test_solution import infer_comparison_mode, outputs_match


class StatementComparisonTests(unittest.TestCase):
    def test_explicit_order_rules(self):
        for sentence, mode in (
            ("出力する各行の順番は任意です。", "unordered-lines"),
            ("出力する全ての整数の順序は自由である。", "unordered-tokens"),
            ("出力する文字の順番は問わない。", "unordered-characters"),
        ):
            with self.subTest(mode=mode):
                self.assertEqual(infer_comparison_mode("## 出力\n<p>" + sentence + "</p>"), mode)

    def test_ambiguous_or_ordered_output(self):
        for sentence in (
            "出力する文字の順番は任意ではない。",
            "出力する各行の順番は任意です。1行目に個数を出力せよ。",
            "条件を満たす答えが複数ある場合、どれでもよい。",
            "数字を小さい順に出力せよ。",
        ):
            with self.subTest(sentence=sentence):
                self.assertIsNone(infer_comparison_mode("## 出力\n<p>" + sentence + "</p>"))

    def test_order_constraint_in_problem_statement(self):
        self.assertIsNone(infer_comparison_mode(
            "## 問題文\n<p>答えを辞書順に並べる。</p>\n"
            "## 出力\n<p>出力する文字の順番は任意です。</p>"
        ))

    def test_exact_and_character_counts(self):
        self.assertFalse(outputs_match(b"cba", b"abc", "auto"))
        self.assertTrue(outputs_match(b"cba", b"abc\n", "unordered-characters"))
        self.assertFalse(outputs_match(b"abb", b"abc", "unordered-characters"))
        self.assertFalse(outputs_match(b"a bc", b"abc", "unordered-characters"))


if __name__ == "__main__":
    unittest.main()
