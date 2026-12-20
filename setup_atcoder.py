
#!/usr/bin/env python3
"""AtCoderの問題フォルダ、サンプル、問題文を準備する。"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
TEMPLATES = ROOT / "templates"
SOLUTIONS = ROOT / "solutions"

PROBLEM_RE = re.compile(
    r"^/contests/([a-zA-Z0-9_-]+)/tasks/([a-zA-Z0-9_-]+)/?$"
)


def parse_problem_url(url):
    parsed = urlparse(url.strip())

    if parsed.scheme != "https" or parsed.hostname != "atcoder.jp":
        raise ValueError("AtCoderの問題URLを指定してください")

    match = PROBLEM_RE.fullmatch(parsed.path)
    if not match:
        raise ValueError("問題ページのURLが正しくありません")

    contest, task = match.groups()

    prefix = contest + "_"
    problem = (
        task[len(prefix):]
        if task.startswith(prefix)
        else task
    )

    return (
        contest.lower(),
        problem.lower(),
        f"https://atcoder.jp{parsed.path.rstrip('/')}"
    )


def available_templates():
    return {
        p.stem: p
        for p in sorted(TEMPLATES.glob("*.py"))
        if p.is_file()
    }


def select_template(requested=None):
    templates = available_templates()

    if "basic" not in templates:
        raise FileNotFoundError(
            "templates/basic.py がありません"
        )

    if requested is not None:
        if requested not in templates:
            raise ValueError(
                f"テンプレート '{requested}' がありません"
            )
        return templates[requested]

    names = [
        "basic",
        *[name for name in templates if name != "basic"]
    ]

    print("\nテンプレートを選択してください:")

    for i, name in enumerate(names):
        suffix = " (デフォルト)" if i == 0 else ""
        print(f"{i}: {name}{suffix}")

    while True:
        choice = input("番号 [0]: ").strip()

        if not choice:
            return templates["basic"]

        if choice.isdigit() and int(choice) < len(names):
            return templates[names[int(choice)]]

        print("表示された番号を入力してください。")


def find_oj():
    executable = shutil.which("oj")

    if executable:
        return executable

    # WindowsでPATHが通っていない場合にも対応
    try:
        import sysconfig

        scripts = Path(
            sysconfig.get_path("scripts", scheme="nt_user")
        )

        for name in ("oj.exe", "oj"):
            candidate = scripts / name

            if candidate.is_file():
                return str(candidate)

    except (KeyError, ValueError, OSError):
        pass

    raise FileNotFoundError(
        "ojが見つかりません。"
        "online-judge-toolsを確認してください"
    )


def download_statement(url, destination):
    from scripts.problem_statement import fetch_statement

    if destination.exists():
        print(f"既存の問題文を保持: {destination.name}")
        return
    print(f"問題文取得中: {url}")
    markdown = fetch_statement(url)
    destination.write_text(markdown, encoding="utf-8")
    print(f"保存: {destination.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(
        description="AtCoder問題のフォルダを準備します"
    )

    parser.add_argument(
        "url",
        nargs="?",
        help="AtCoderの問題URL"
    )

    parser.add_argument(
        "--template",
        "-t",
        help="使用するテンプレート名"
    )

    args = parser.parse_args()

    try:
        url = args.url or input(
            "AtCoder problem URL: "
        ).strip()

        contest, problem, canonical_url = (
            parse_problem_url(url)
        )

        directory = SOLUTIONS / contest / problem
        main_file = directory / "main.py"

        if main_file.exists():
            print(f"既存の解答を保持: {main_file}")

        else:
            template = select_template(args.template)

            directory.mkdir(
                parents=True,
                exist_ok=True
            )

            main_file.write_text(
                template.read_text(encoding="utf-8"),
                encoding="utf-8"
            )

            print(
                f"作成: {main_file.relative_to(ROOT)}"
                f" (template: {template.stem})"
            )

        test_dir = directory / "test"

        if test_dir.exists():
            print("サンプルは取得済みです")

        else:
            oj = find_oj()

            print(f"サンプル取得中: {canonical_url}")

            result = subprocess.run(
                [oj, "download", canonical_url],
                cwd=directory,
                check=False
            )

            if result.returncode != 0:
                print(
                    "サンプル取得に失敗しました",
                    file=sys.stderr
                )
                return result.returncode

        download_statement(canonical_url, directory / "problem.md")

        print(
            f"\n準備完了: {directory.relative_to(ROOT)}"
        )
        print(
            "main.pyを開いてCtrl+Shift+Bでテスト！"
        )

        return 0

    except (
        ValueError,
        FileNotFoundError,
        EOFError,
        KeyboardInterrupt,
        OSError,
        ImportError
    ) as exc:
        print(f"エラー: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
