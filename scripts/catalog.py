"""共通目録からGitHub・ローカル用Markdownと静的サイト用の検索レコードを生成する。"""
import argparse
import csv
import json
import posixpath
import re
from collections import Counter
from dataclasses import asdict
from pathlib import Path

from library.examples import examples
from library.methods import methods
from library.operations import GROUPS, OPERATIONS
from library.practice import PRACTICE
from library.problems import PROBLEMS
from library.reviews import reviews

ROOT = Path(__file__).resolve().parents[1]
LEGACY = list(csv.DictReader((ROOT / "scripts/legacy.tsv").read_text(encoding="utf-8").splitlines(),
                             delimiter="\t"))
PAGES = sorted(p.relative_to(ROOT).as_posix() for folder in
               ("algorithms", "learning-notes", "techniques", "contests")
               for p in (ROOT / folder).rglob("*.md"))
BACK = "[困りごと索引](../problem-solving-index.md) · [トップ](../README.md)"
AUTO = "<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->"
TITLES = {"problems": "過去問を探す", "methods": "解法名から探す", "python": "Pythonの書き方",
          "reviews": "コンテストを振り返る", "notes": "問題別の最初の一手", "migration": "旧教材と現在の入口"}
DIMENSIONS = ("N は要素・人数、Q は質問数、K は種類・選択数、X は目標値、U は値域上限。"
              "H×W は盤面、V と E は頂点・辺、M はもう一方の列や辺・票の数。個別の定義は各問題を参照。")
TIPS = ("検索の言い換えと注意点は編集上の補足。解答ファイルや練習リンクだけから参加・提出・ACを推定しません。"
        "自作予想と教材の小例は公式の問題数に含めません。")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def gather():
    problem_set = PROBLEMS + PRACTICE
    technique = list(methods())
    demos = list(examples(ROOT, {x.id: x for x in technique}, PAGES))
    items = problem_set + demos + [op.entry for op in OPERATIONS] + technique + list(reviews(problem_set))
    validate(items)
    return {entry.id: entry for entry in items}


def validate(items):
    ids = set()
    for item in items:
        if not re.fullmatch("[a-z][a-z0-9-]*", item.id) or item.id in ids:
            raise ValueError(f"IDが不正または重複: {item.id}")
        ids.add(item.id)
        if not all([item.kind, item.title, item.path, item.summary, item.source]):
            raise ValueError(f"必須項目不足: {item.id}")
        if not 0 <= item.primary < len(item.approaches):
            raise ValueError(f"主要解法の範囲外: {item.id}")
        if any(not a.name or not a.time or a.level not in ("基本", "応用") for a in item.approaches):
            raise ValueError(f"解法の指定不足: {item.id}")
        if item.kind == "問題" and not all([item.first, item.trap, item.space, item.context]):
            raise ValueError(f"問題の記録不足: {item.id}")
    for item in items:
        for ref in item.related + ([item.review] if item.review else []):
            if ref not in ids:
                raise ValueError(f"{item.id} の参照先がありません: {ref}")
    recorded = {e.path.split("#")[0] for e in items}
    missing = set(PAGES) - recorded - {"learning-notes/retry.md"}
    if missing:
        raise ValueError(f"目録未登録: {sorted(missing)}")


def url(path, folder="catalog"):
    file, mark, anchor = path.partition("#")
    return posixpath.relpath(file, folder) + mark + anchor


def cell(text):
    return text.replace("|", "&#124;").replace("<", "&lt;").replace("\n", " ")


def link(entry, folder="catalog"):
    title = cell(entry.title)
    if entry.kind == "Python":
        title = f"`{title}`"
    return f"[{title}]({url(entry.path, folder)})"


def times(e):
    if len(e.approaches) == 1:
        return e.main.time
    sep = "、" if e.kind == "振り返り" else " → "
    return sep.join(a.name + " " + a.time for a in e.approaches)


def table(rows, header, anchors=None):
    lines = ["|" + "|".join(header) + "|", "|" + "---|"*len(header)]
    for index, row in enumerate(rows):
        anchor = f'<a id="{anchors[index]}"></a>' if anchors and index in anchors else ""
        lines.append("|" + anchor + "|".join(cell(x) for x in row) + "|")
    return lines + [""]


def related(items, keys, folder="catalog"):
    return " · ".join(f"{link(items[k], folder)}（{times(items[k])}・{items[k].summary}）" for k in keys)


def section(anchor, title):
    return [f'<a id="{anchor}"></a>', "", "## " + title, ""]


def note_id(e):
    return e.id if e.path.startswith("catalog/notes.md") else "note-" + e.id


def target(e, items):
    return link(items[e.review]) if e.review else f"[一手・注意点](notes.md#{note_id(e)})"


def problems(items, entries):
    lines = [TIPS, "", DIMENSIONS, "", "[問題ごとの解法と空間](notes.md) · [大会別](reviews.md) · "
             "[自作予想](#predictions) · [教材の小例](#examples)", ""]
    groups = [("atcoder", "AtCoder"), ("paiza", "paiza"), ("predictions", "自作・非公式"), ("examples", "教材の小例")]
    for anchor, source in groups:
        group = [e for e in entries if e.source == source]
        if source == "AtCoder":
            # ABCは大会番号の降順、同じ大会は問題記号の昇順。practice2は別枠で末尾。
            group.sort(key=lambda e: (-int(e.id[3:6]) if e.id.startswith("abc") else 0, e.id))
        lines += section(anchor, f"{source}（{len(group)}件）")
        if source == "AtCoder":
            contests = Counter(e.id.split("-")[0] for e in group)
            lines += [" · ".join(f"[{c.upper()}](#contest-{c})" for c, count in contests.items()
                               if count > 1), ""]
        rows = []
        anchors = {}
        for e in group:
            desc = e.summary if e.context == e.main.name else e.context + "。"+e.summary
            if e.aliases:
                desc += " ／ " + "・".join(e.aliases)
            name = link(e)
            if source == "AtCoder":
                contest = e.id.split("-")[0]
                if contests[contest] > 1 and f"contest-{contest}" not in anchors.values():
                    anchors[len(rows)] = f"contest-{contest}"
            rows.append([name, times(e), desc, e.main.name, target(e, items)])
        lines += table(rows, ["出典・問題名", "時間（比較用 → 主解）", "主な内容・検索語", "主要解法", "復習"], anchors)
    return lines


def problem_notes(items, entries):
    lines = [TIPS, "", DIMENSIONS, "", "空間は補助／入力保持込み。逐次処理では処理済みの行を保持しません。"
             "個別の更新・質問がない場合は1入力を直接処理する合計時間です。", "", "[過去問の全件表](problems.md)", ""]
    previous = {key: p for p in PAGES for key in re.findall(r'<a id="practice-([^"]+)"', read(p))}
    for e in entries:
        lines += section(note_id(e), e.title)
        links = [f"[{e.source}の問題]({e.original})"] if e.original else [e.source]
        if not e.path.startswith("catalog/notes"):
            links.append(f"[教材を開く]({url(e.path)})")
        if e.id in previous:
            links.append(f"[元の練習欄]({url(previous[e.id])}#practice-{e.id})")
        if e.review:
            links.append(link(items[e.review]))
        lines += [" · ".join(links), "", f"**{e.context}**　{e.summary}。", "",
                  f"- 最初の一手　{e.first}。", f"- 確認すること　{e.trap}。",
                  f"- 時間　{times(e)}。{e.phases}", f"- 空間　{e.space}", ""]
        if e.related:
            lines += [related(items, e.related), ""]
    return lines


def api_pages(items):
    for group, title in GROUPS.items():
        ops = [op for op in OPERATIONS if op.entry.path.startswith(f"python/{group}.md#")]
        lines = ["# " + title, "", AUTO, "", "[Python操作表](../catalog/python.md) · " + BACK, "",
                 "Python 3.11。N は要素数、K は異なるキー数、L は文字数。時間は通常の整数・キーでの目安。"
                 "空間は操作に必要な追加分を中心に示し、元の列を保持すればその分も必要です。", ""]
        for op in ops:
            e = op.entry
            lines += section(e.id, e.title)
            lines += [f"**{e.summary}**", ""]
            if op.stdin:
                lines += ["標準入力", "", "```text", op.stdin.rstrip("\n"), "```", ""]
            lines += ["```python", op.code, "```", "", "実行結果", "", "```text", op.output, "```", "",
                      f"- 引数　{op.arguments}", f"- 戻り値・添字　{op.result}", f"- 元の値　{op.mutation}",
                      f"- 時間　{e.main.time}。空間　{e.space}", f"- 失敗例　{e.trap}", ""]
            if op.extra:
                lines += [op.extra.strip(), ""]
            lines += [related(items, e.related, "python"), "", "[操作表へ戻る](../catalog/python.md)", ""]
        yield f"python/{group}.md", lines


def review_table(items, entries):
    lines = ["[解説を隠して再演習](../learning-notes/retry.md) · [新しい大会の記入欄](../learning-notes/retry.md#template)",
             "", "本番と明記したもの以外は問題別の学習記録や解説への案内です。結果の空欄から正誤は判定しません。", ""]
    for e in entries:
        lines += section(e.id, e.title + "（" + e.context + "）")
        if not e.path.startswith("catalog/"):
            lines += [link(e) + "　" + e.summary, ""]
        group = [items[k] for k in e.related]
        lines += table([(link(p), times(p), p.summary, p.trap, p.first) for p in group],
                       ["問題", "時間", "主な内容", "復習で確認", "次に試すこと"])
    return lines


def migration(items):
    lines = ["改修前の `b7de419` を基準にした対応表。元のパスはすべて維持。リンク数は Markdown のリンク記法、"
             "固定アンカー数は明示した id を計数。章見出しの自動生成IDと区別します。", "",
             "旧54ページは問題15本（振り返り一覧13本と予想2本）、技術・学習ノート37本、入口2本。"
             "リンク559件（内部520件）、固定アンカー25件。番号が未記載だったカード移動は公式との照合で ABC484 C に対応。"
             "左移動の教材も同じ設定の ABC484 D から引けます。", "",
             "旧ノート内の練習先・逆順処理の関連問題と、解答フォルダでのみ扱っていた練習先を含めて集約。"
             "設問が同じものは1件とし、別解はその中で比較します。新たに ABC489 C・D と paiza の仕事を収録。"
             "章中の短い例や確認問題は別枠です。", "",
             "`sorting/sort.md` は本文がないため除外。個人の作業中の解答・取得した問題文・提出履歴は収集しません。"
             "末尾に引用符がある旧フォルダの C/D は自作予想に対応し、公式の ABC489 から分離。"
             "大会の記入用紙は振り返り一覧から開けます。", ""]
    rows = []
    for old in LEGACY:
        page = old["path"]
        refs = [e for e in items.values() if e.path.split("#")[0] == page and e.source != "教材の小例"]
        destinations = " / ".join(f"[{e.id}]({url(e.path)})" for e in refs)
        rows.append([f"[{page}]({url(page)})", old["links"], old["anchors"] or "—", destinations or "入口を維持"])
    return lines + table(rows, ["旧パス＝現在のパス", "旧リンク数", "旧固定アンカー", "目録IDと章"])


def home(items):
    groups = [("最近追加した問題", "abc489-c abc489-d abc488-d paiza-work"),
              ("よく引くPython", "py-get py-bisect-right py-extend"),
              ("制約から試す基本形", "count pairs abc240-c dp-jump"),
              ("大会別振り返り", "abc489-review abc487-review")]
    lines = []
    for title, ids in groups:
        lines += ["## " + title, ""]
        group = [items[k] for k in ids.split()]
        lines += table([(link(e, "."), times(e), e.summary, link(items[e.related[0]], ".")) for e in group],
                       ["名前", "時間計算量", "主な内容", "次に読む"])
    return "\n".join(lines)


def render(items):
    entries = list(items.values())
    by_kind = {kind: [e for e in entries if e.kind == kind] for kind in ("問題", "振り返り", "Python", "解法")}
    for file, lines in api_pages(items):
        yield file, lines
    for key, title in TITLES.items():
        lines = ["# " + title, "", AUTO, "", BACK, ""]
        if key == "problems":
            lines += problems(items, by_kind["問題"])
        elif key == "notes":
            lines += problem_notes(items, by_kind["問題"])
        elif key == "reviews":
            lines += review_table(items, by_kind["振り返り"])
        elif key == "migration":
            lines += migration(items)
        elif key == "python":
            lines += ["Python 3.11。N は要素数、K はキー数、L は文字数。各行から動く例と実行結果へ。", ""]
            for group, name in GROUPS.items():
                lines += ["## " + name, ""]
                lines += table([(link(e), e.main.time, e.summary, "・".join(e.aliases)) for e in by_kind["Python"]
                                if e.main.name == name], ["操作", "時間", "主な内容", "検索語"])
        elif key == "methods":
            lines += [DIMENSIONS, "", "[制約別の時間と空間](../learning-notes/cost.md) · [問題文から選ぶ](../learning-notes/basics.md)", ""]
            for level in ("基本", "応用"):
                lines += ["## " + level + "の解法", ""]
                lines += table([(link(e), e.main.time, e.summary, related(items, e.related[:1]))
                                for e in by_kind["解法"] if e.main.level == level], ["名前", "時間", "主な内容", "練習・関連"])
        yield f"catalog/{key}.md", lines
    start, end = "<!-- catalog:start -->", "<!-- catalog:end -->"
    intro, rest = read("README.md").split(start)
    _, tail = rest.split(end)
    before, rest = tail.split("<!-- reviews:start -->")
    _, after = rest.split("<!-- reviews:end -->")
    review_rows = [(link(e, "."), times(e), e.summary, link(items[e.review], "."))
                   for e in entries if e.review]
    yield "README.md", [intro + start, "", home(items), end + before + "<!-- reviews:start -->", "",
                        *table(review_rows, ["問題", "時間", "主な内容", "振り返り"]), "<!-- reviews:end -->" + after]

def body_for_search(item, docs):
    if item.kind == "Python":
        # 操作と無関係な関連問題のタイトルは横断検索しない。
        op = next(op for op in OPERATIONS if op.entry.id == item.id)
        return " ".join((op.arguments, op.result, op.mutation, op.extra))[:1200]
    if item.path.startswith("catalog/notes.md"):
        return item.phases
    path, _, anchor = item.path.partition("#")
    source = docs[path]
    if anchor:
        source = source.partition(f'<a id="{anchor}"></a>')[2].strip()
        # 先頭に連続する別名のアンカーや見出しを飛ばし、隣の教材を混ぜない。
        source = re.sub(r'^(?:<a id="[^"]+"></a>\s*)+', '', source)
        source = re.split(r'\n(?:## |<a id="(?:py-|drill-))', source, 1)[0]
    source = re.sub(r"```.*?```|<[^>\n]*>|\]\([^)]+\)", " ", source, flags=re.S)
    return " ".join(source.split())[:1200]


def search_data(items, docs):
    result = []
    for e in items.values():
        row = asdict(e)
        row["body"] = body_for_search(e, docs)
        row["time"] = times(e)
        row["method"] = e.main.name
        row["level"] = e.main.level
        file, marker, anchor = e.path.partition("#")
        row["url"] = file.removesuffix(".md").removesuffix("README").rstrip("/") + "/" + marker + anchor
        result.append(row)
    return json.dumps(result, ensure_ascii=False, separators=(",", ":"))


def verify_docs(docs, items):
    anchors = {}
    targets = []
    for path, text in docs.items():
        if len(re.findall(r"^```", text, re.M)) % 2:
            raise ValueError(f"コードフェンス未終了: {path}")
        plain = re.sub(r"```.*?```", "", text, flags=re.S)
        names = re.findall(r'<a id="([^"]+)"></a>', plain)
        if len(names) != len(set(names)):
            raise ValueError(f"アンカー重複: {path}")
        anchors[path] = set(names)
        for dest in re.findall(r"\]\(([^)\n]+)\)", plain):
            if dest.startswith(("https://", "http://")):
                continue
            file, marker, anchor = dest.partition("#")
            target = posixpath.normpath(posixpath.join(posixpath.dirname(path), file)) if file else path
            targets.append((path, target + marker + anchor))
    for old in LEGACY:
        if old["path"] not in docs:
            raise ValueError(f"旧ページがありません: {old['path']}")
        for key in filter(None, old["anchors"].split(",")):
            targets.append(("旧アンカー", old["path"] + "#" + key))
    targets.extend((item.id, item.path) for item in items.values())
    missing = []
    for origin, dest in targets:
        page, _, anchor = dest.partition("#")
        if (page not in docs and (page.endswith(".md") or not (ROOT / page).is_file())
                or anchor and anchor not in anchors.get(page, set())):
            missing.append(f"{origin} → {dest}")
    if missing:
        raise ValueError("リンク切れ\n" + "\n".join(missing[:20]))
    for page in PAGES:
        if "../problem-solving-index.md" not in docs[page]:
            raise ValueError(f"索引への戻りリンク不足: {page}")
    known = {x.id for x in items.values()}
    for page in PAGES:
        for key in re.findall(r'<a id="((?:demo|drill|model|practice)-[^"]+)"', docs[page]):
            if key.removeprefix("practice-") not in known:
                raise ValueError(f"章の登録漏れ: {page}#{key}")
        for task in re.findall(r'atcoder\.jp/contests/\w+/tasks/(\w+)', docs[page]):
            if task.replace("_", "-") not in known:
                raise ValueError(f"公式問題の登録漏れ: {page} {task}")
    for folder in ("python", "catalog"):
        for path in (ROOT / folder).glob("*.md"):
            if path.relative_to(ROOT).as_posix() not in docs:
                raise ValueError(f"生成対象外の一覧: {path}")
    for path, value in docs.items():
        if path.startswith(("catalog/", "python/")):
            columns = None
            for line in re.sub(r"```.*?```", "", value, flags=re.S).splitlines():
                if not line.startswith("|"):
                    columns = None
                elif columns is None:
                    columns = line.count("|")
                elif line.count("|") != columns:
                    raise ValueError(f"列数が異なる表: {path} {line}")
    print(f"教材 {len(docs)} ページ、参照 {len(targets)} 件、固定アンカー {sum(map(len, anchors.values()))} 個")


def generate(check=False):
    items = gather()
    generated = {name: "\n".join(lines).rstrip()+"\n" for name, lines in render(items)}
    docs = {name: read(name) for name in PAGES + ["problem-solving-index.md"]}
    docs.update(generated)
    verify_docs(docs, items)
    stale = []
    for path, expected in generated.items():
        out = ROOT / path
        if not out.exists() or read(path) != expected:
            stale.append(path)
            if not check:
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(expected, encoding="utf-8", newline="\n")
    if check and stale:
        raise ValueError("一覧を再生成してください: " + ", ".join(stale))
    print(f"目録 {len(items)} 件、生成差分 {len(stale)} ファイル")
    return docs, search_data(items, docs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="差分があれば失敗。書き込まない")
    options = parser.parse_args()
    generate(options.check)
