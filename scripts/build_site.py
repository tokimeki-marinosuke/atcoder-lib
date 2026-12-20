"""公開対象のみを build/docs に用意し、同じ設定で Windows と CI をビルドする。"""
import argparse
import json
import os
import re
import shutil
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit

from mkdocs.__main__ import cli

from catalog import ROOT, generate

BUILD = ROOT / "build"
DOCS = BUILD / "docs"
SITE = BUILD / "site"


def prepare():
    docs, records = generate(check=True)
    for path in (BUILD, DOCS, SITE):
        if path.resolve() != path:
            raise ValueError(f"生成先がリポジトリ内の通常のディレクトリではありません: {path}")
    if DOCS.exists():
        shutil.rmtree(DOCS)
    for name, content in docs.items():
        if name == "README.md":
            # 静的な入口はJSが無効でも残す。
            content = re.sub(r"<!-- local:start -->.*?<!-- local:end -->",
                             '<div id="catalog-home"></div>', content, flags=re.S)
        dest = DOCS / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8", newline="\n")
    # 従来公開していたABC487とテストコードだけを対象にし、個人の問題文などをコピーしない。
    for folder, extensions in [("tests", {".py"}), ("solutions/abc487", {".py", ".in", ".out"})]:
        for p in (ROOT / folder).rglob("*"):
            if not p.is_file() or p.suffix not in extensions or "__pycache__" in p.parts:
                continue
            dest = DOCS / p.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, dest)
    assets = DOCS / "assets"
    assets.mkdir()
    for name in ("library.css", "library.js"):
        shutil.copyfile(ROOT / "web" / name, assets / name)
    (assets / "catalog.json").write_text(records, encoding="utf-8")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.article = False

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "article":
            self.article = True
        if "id" in data:
            if self.article and data["id"] in self.ids:
                raise ValueError(f"HTMLのidが重複: {data['id']}")
            self.ids.add(data["id"])
        if self.article and tag == "a" and "href" in data:
            self.links.append(data["href"])

    def handle_endtag(self, tag):
        if tag == "article":
            self.article = False


def check_html():
    pages = {}
    for path in SITE.rglob("index.html"):
        parser = Links()
        parser.feed(path.read_text(encoding="utf-8"))
        pages[path.relative_to(SITE).as_posix()] = parser
    errors = []
    count = 0
    # JSが生成するリンクも /atcoder-lib/ を基点として検証する。
    catalog = json.loads((SITE / "assets/catalog.json").read_text(encoding="utf-8"))
    pages["index.html"].links.extend(row["url"] for row in catalog)
    for name, parser in pages.items():
        for dest in parser.links:
            parts = urlsplit(urljoin("https://example.org/atcoder-lib/" + name, dest))
            if parts.netloc != "example.org":
                continue
            count += 1
            local = unquote(parts.path).removeprefix("/atcoder-lib/")
            if not local or local.endswith("/"):
                local += "index.html"
            if not (SITE / local).is_file() or (parts.fragment and
                    (local not in pages or unquote(parts.fragment) not in pages[local].ids)):
                errors.append(f"{name} → {dest}")
    if errors:
        raise ValueError("生成HTMLのリンク切れ\n" + "\n".join(errors[:20]))
    print(f"HTML {len(pages)} ページ、本文と検索リンク {count} 件を確認")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", default="build", choices=["build", "serve"])
    args = parser.parse_args()
    os.chdir(ROOT)
    prepare()
    flags = ["build", "--strict"] if args.action == "build" else ["serve"]
    cli(args=flags, prog_name="mkdocs", standalone_mode=False)
    if args.action == "build":
        check_html()


if __name__ == "__main__":
    main()
