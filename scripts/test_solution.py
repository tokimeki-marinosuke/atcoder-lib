"""Run a Python solution against its local samples and show plain output."""

import argparse
from collections import Counter
from html import unescape
from itertools import chain, zip_longest
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import unicodedata


SAMPLE_COLORS = (96, 95, 93, 94, 92)
COMPARE_MODES = ("exact", "unordered-lines", "unordered-tokens", "unordered-characters")


def color(text, code):
    if sys.stdout.isatty():
        return f"\033[{code}m{text}\033[0m"
    return text


def show_output(label, data):
    print(label)
    if not data:
        print("(empty)")
        return
    output = data.replace(b"\r\n", b"\n").decode("utf-8", errors="replace")
    print(output, end="" if output.endswith("\n") else "\n")


def character_width(char):
    if unicodedata.combining(char):
        return 0
    return 2 if unicodedata.east_asian_width(char) in ("W", "F") else 1


def display_width(text):
    return sum(character_width(char) for char in text)


def wrap_line(line, width):
    """Keep spaces and wrap at the display width, including Japanese text."""
    part = []
    used = 0
    for char in line:
        size = character_width(char)
        if used + size > width:
            yield "".join(part)
            part = []
            used = 0
        part.append(char)
        used += size
    yield "".join(part)


def output_lines(data):
    if data is None:
        return ["(missing)"]
    if not data:
        return ["(empty)"]
    text = data.replace(b"\r\n", b"\n").decode("utf-8", errors="replace")
    return text.removesuffix("\n").expandtabs().split("\n")


def show_comparison(actual, expected, sample_color):
    actual_label = "Actual output"
    expected_label = "Expected output"
    columns = shutil.get_terminal_size(fallback=(80, 24)).columns
    max_width = (columns - 3) // 2
    if max_width < len(expected_label):
        show_output(color(actual_label + ":", sample_color), actual)
        if expected is not None:
            show_output(color(expected_label + ":", sample_color), expected)
        return

    actual_lines = output_lines(actual)
    expected_lines = output_lines(expected)
    width = min(
        max_width,
        max(map(display_width, chain((actual_label, expected_label), actual_lines, expected_lines))),
    )

    def show_row(left, right, heading=False):
        padding = " " * (width - display_width(left))
        if heading:
            print(color(f"{left}{padding} | {right}", sample_color))
        else:
            print(f"{left}{padding} {color('|', sample_color)} {right}")

    show_row(actual_label, expected_label, heading=True)
    print(color("-" * width + "-+-" + "-" * width, sample_color))
    for left, right in zip_longest(actual_lines, expected_lines, fillvalue=""):
        for left_part, right_part in zip_longest(
            wrap_line(left, width), wrap_line(right, width), fillvalue=""
        ):
            show_row(left_part, right_part)


def outputs_match(actual, expected, mode):
    actual = actual.replace(b"\r\n", b"\n")
    expected = expected.replace(b"\r\n", b"\n")
    if mode == "unordered-lines":
        return Counter(tuple(line.split()) for line in actual.splitlines()) == Counter(
            tuple(line.split()) for line in expected.splitlines()
        )
    if mode == "unordered-tokens":
        return Counter(actual.split()) == Counter(expected.split())
    if mode == "unordered-characters":
        actual_tokens = actual.split()
        expected_tokens = expected.split()
        if len(actual_tokens) != 1 or len(expected_tokens) != 1:
            return False
        return Counter(actual_tokens[0].decode("utf-8", errors="surrogateescape")) == Counter(
            expected_tokens[0].decode("utf-8", errors="surrogateescape")
        )
    return actual == expected


def statement_section(markdown, heading):
    match = re.search(
        rf"^##[ \t]+{re.escape(heading)}[ \t]*\n(.*?)(?=^##[ \t]|\Z)",
        markdown,
        re.MULTILINE | re.DOTALL,
    )
    return match.group(1) if match else ""


def compact_text(html):
    text = unescape(re.sub(r"</?[^>]+>", "", html))
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text)).replace("`", "")


def infer_comparison_mode(markdown):
    """Recognize explicit, whole-output order rules in the downloaded statement."""
    statement = statement_section(markdown, "問題文")
    output = compact_text(statement_section(markdown, "出力"))
    if not output:
        return None
    order_constraints = r"昇順|降順|辞書順|入力順|小さい順|大きい順|先頭|最初|最後|行目|続いて|順に"
    if re.search(order_constraints, output + compact_text(statement)):
        return None

    order_free = r"(?:任意(?:である|です|でよい)?|自由(?:である|です|でよい)?|問わない|問いません)"
    rules = (
        ("unordered-lines", r"(?:出力する|出力の)(?:すべての|全ての)?(?:各行|行)"),
        ("unordered-tokens", r"(?:出力する|出力の)(?:すべての|全ての)(?:整数|要素|値|番号)"),
        ("unordered-characters", r"(?:出力する|出力の)(?:すべての|全ての)?文字"),
    )
    sentences = output.split("。")
    matches = [
        mode
        for mode, subject in rules
        if any(re.fullmatch(subject + r"の順(?:番|序)は" + order_free, sentence)
               for sentence in sentences)
    ]
    if len(matches) == 1:
        return matches[0]

    # A string consisting of exactly one copy of every character in the input.
    # Require the complete three-condition list and the free-answer output rule.
    conditions = [compact_text(item) for item in re.findall(r"<li>(.*?)</li>", statement, re.DOTALL)]
    if (
        len(conditions) == 3
        and re.fullmatch(r"Tは英小文字からなる。?", conditions[0])
        and re.fullmatch(r"Sに1回以上現れる文字はTにちょうど1回現れる。?", conditions[1])
        and re.fullmatch(r"Sに現れない文字はTにも現れない。?", conditions[2])
        and "条件を満たすTが複数存在する場合、どれを出力しても正答となる" in output
        and "条件を満たすTを一行に出力" in output
    ):
        return "unordered-characters"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("solution", type=Path)
    parser.add_argument(
        "--mode",
        choices=("auto", *COMPARE_MODES),
        default="auto",
    )
    args = parser.parse_args()
    solution = args.solution.resolve()
    if not solution.is_file() or solution.suffix != ".py":
        print("Open a Python solution file before running the test.")
        return 1

    test_dir = solution.parent / "test"
    cases = sorted(test_dir.glob("*.in"))
    if not cases:
        print(f"No cases found: {solution.parent / 'test'}")
        return 1

    mode = args.mode
    mode_file = test_dir / "comparison-mode.txt"
    if mode == "auto" and mode_file.is_file():
        mode = mode_file.read_text(encoding="utf-8").strip()
        if mode not in COMPARE_MODES:
            print(f"Invalid comparison mode: {mode_file}")
            return 1
    elif mode == "auto":
        statement_file = solution.parent / "problem.md"
        if statement_file.is_file():
            inferred_mode = infer_comparison_mode(statement_file.read_text(encoding="utf-8"))
            if inferred_mode is not None:
                mode = inferred_mode
                print("Comparison rule detected from problem.md")
    print(f"Comparison mode: {mode}")
    passed = 0
    order_matches = 0
    for index, input_path in enumerate(cases):
        sample_color = SAMPLE_COLORS[index % len(SAMPLE_COLORS)]
        output_path = input_path.with_suffix(".out")
        expected = output_path.read_bytes() if output_path.is_file() else None
        start = time.perf_counter()
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(solution)],
            input=input_path.read_bytes(),
            capture_output=True,
            cwd=solution.parent,
        )
        elapsed = time.perf_counter() - start

        if result.returncode != 0:
            status = f"RE (exit code {result.returncode})"
        elif expected is None:
            status = "Missing expected output"
        elif outputs_match(result.stdout, expected, mode):
            status = "AC"
            passed += 1
        elif mode == "auto" and outputs_match(result.stdout, expected, "unordered-lines"):
            status = "ORDER MATCH (lines)"
            order_matches += 1
        elif mode == "auto" and outputs_match(result.stdout, expected, "unordered-tokens"):
            status = "ORDER MATCH (tokens)"
            order_matches += 1
        elif mode == "auto" and outputs_match(result.stdout, expected, "unordered-characters"):
            status = "ORDER MATCH (characters)"
            order_matches += 1
        else:
            status = "WA"

        print()
        print(color(f"=== {input_path.stem}: {status} ({elapsed:.3f}s) ===", sample_color))
        show_comparison(result.stdout, expected, sample_color)
        if result.stderr:
            show_output("Standard error:", result.stderr)

    print(f"\nPassed: {passed}/{len(cases)}")
    if order_matches:
        print(f"Order matches: {order_matches} (check whether the problem allows reordering)")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main())
