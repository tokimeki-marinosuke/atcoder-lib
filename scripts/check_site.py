"""任意のブラウザ検査。先に build_site.py で生成。Playwright と Chrome を使う。"""
from contextlib import contextmanager
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "build/site"
PREFIX = "/atcoder-lib/"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SITE), **kwargs)

    def translate_path(self, path):
        return super().translate_path("/" + path.removeprefix(PREFIX))

    def log_message(self, *args):
        pass

    def copyfile(self, source, outputfile):
        try:
            super().copyfile(source, outputfile)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            # 戻る操作でブラウザがダウンロードを取り消すことがある。
            pass


@contextmanager
def server():
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as http:
        thread = Thread(target=http.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{http.server_port}{PREFIX}"
        finally:
            http.shutdown()
            thread.join()


RANKING = {
    "会議|予約|空き部屋|前にやった会議のやつ": {"abc489-c", "interval-overlap"},
    "タスクスケジューリング|paiza 仕事|仕事 paiza": {"paiza-work", "greedy"},
    "サンタ 雪|雪 サンタ|予想D": {"prediction-d"},
    "イルミネーション|クリスマス予想C": {"prediction-c"},
    "ぐるぐる|部屋 一斉移動|一斉移動 部屋|部屋一斉移動": {"abc488-d", "functional"},
    "希望者ゼロ|4と5を消す|交換": {"abc489-d", "functional"},
    "辞書 追加|追加 辞書|キーがない|辞書追加": {"py-dict", "py-get"},
    "以下の個数|最後の添字": {"py-bisect-right"},
    "未満|以上": {"py-bisect-left"},
    "配列をまとめる": {"py-extend", "abc488-d"},
    "ちょうどX|ジャンプ|DP 配列 更新|配列 更新 DP": {"abc240-c", "dp-jump"},
    "価値合計|容量が大きい": {"dp-value"},
    "一番大きい": {"py-max"},
    "何個": {"count"},
    "合計": {"py-sum"},
    "NQ|20万|O(N log N)": {"cost"},
    "ABC489 振り返り|順位表": {"abc489-review"},
}
FIRST = {
    "ABC489-C|４８９ｃ|abc489 c|489C": "abc489-c",
    "ABC489 D": "abc489-d",
    "dict get|dict.get": "py-get",
    "bisect_right()|biseact_right|bisect right|<=": "py-bisect-right",
    "bisect_left|bisect left|<": "py-bisect-left",
    "extend|list.extend": "py-extend",
}


def ranking(page):
    search = page.locator(".lib-search input")
    results = page.locator(".lib-result")
    n = 0
    for checks, limit in [(FIRST, 1), (RANKING, 3)]:
        for queries, expect in checks.items():
            for query in queries.split("|"):
                search.fill(query)
                ids = results.evaluate_all("els => els.slice(0, 3).map(el => el.dataset.id)")
                target = {expect} if isinstance(expect, str) else expect
                assert target.issubset(ids[:limit]), (query, ids, target)
                assert all(results.first.locator(tag).inner_text() for tag in ["strong", ".lib-time", "span:last-child"])
                n += 1
    print(f"検索順位・結果の表示 {n} 件")
    search.fill("会議 ppppppppp")
    assert "全語一致なし" in page.locator(".lib-info").inner_text()
    search.fill("<img onerror=alert(1)>存在しない検索語")
    assert results.count() == 0 and page.locator(".lib-search img").count() == 0
    assert page.locator(".lib-info a").is_visible()
    page.get_by_role("button", name="全件表示", exact=True).click()
    assert results.count() >= 300
    page.locator(".lib-filters select").nth(0).select_option("問題")
    page.locator(".lib-filters select").nth(1).select_option("AtCoder")
    page.locator(".lib-filters select").nth(2).select_option("二分探索")
    page.locator(".lib-filters select").nth(3).select_option("N log N・Q log N")
    page.locator(".lib-filters select").nth(4).select_option("応用")
    assert page.locator('[data-id="abc489-c"]').count() == 1
    assert page.locator('[data-id="abc240-c"]').count() == 0
    page.locator(".lib-info button").first.click()
    assert page.locator(".lib-filters select").first.input_value() == ""
    page.locator(".lib-controls button").first.click()
    assert results.count() == 0


def navigation(page, base):
    search = page.locator(".lib-search input")
    search.fill("会議")
    page.locator(".lib-filters select").first.select_option("問題")
    search.focus()
    search.dispatch_event("compositionstart")
    search.press("Enter")
    search.dispatch_event("compositionend")
    assert page.url.startswith(base + "?")
    search.press("ArrowDown")
    assert page.evaluate("document.activeElement.dataset.id") == "abc489-c"
    page.keyboard.press("Enter")
    page.wait_for_url(base + "contests/ABC489-C/")
    # コピーは選択文字列を検査し、OSのクリップボードは上書きしない。
    page.evaluate("""document.addEventListener("copy", e => {
        window.copied = String(getSelection())
        e.preventDefault()
    }, true)""")
    page.locator('article [data-md-type="copy"]').nth(1).click()
    assert "bisect_right(ends, S)" in page.evaluate("window.copied || ''")
    page.go_back()
    page.wait_for_selector(".lib-result")
    assert search.input_value() == "会議"
    assert page.locator(".lib-filters select").first.input_value() == "問題"
    page.locator(".lib-controls button").last.click()
    target = page.locator('[data-id="py-bisect-right"]')
    target.evaluate("el => el.scrollIntoView({block: 'center'})")
    y = page.evaluate("scrollY")
    target.click()
    page.wait_for_url(base + "python/bisect/#py-bisect-right")
    page.wait_for_timeout(300)
    assert 0 <= page.locator("#py-bisect-right").bounding_box()["y"] < 300
    page.go_back()
    page.wait_for_function("y => Math.abs(scrollY-y) < 8", arg=y)
    # サブディレクトリからの検索。語と選択条件は元ページ内だけで復元。
    page.goto(base + "contests/predictions/2026-christmas/D/")
    page.locator(".lib-open").click()
    page.wait_for_selector(".lib-filters select")
    search.fill("ABC489 D")
    search.press("Enter")
    page.wait_for_url(base + "contests/ABC489-D/")
    assert page.locator('article h1').inner_text().startswith("ABC489 D")
    page.goto(base)
    page.wait_for_selector(".lib-filters select")
    search.fill("abc489-c")
    for _ in range(10):
        page.keyboard.press("Tab")
        if page.evaluate("document.activeElement.dataset.id") == "abc489-c":
            break
    assert page.evaluate("document.activeElement.dataset.id") == "abc489-c"
    page.keyboard.press("Enter")
    page.wait_for_url(base + "contests/ABC489-C/")
    page.go_back()
    page.wait_for_selector(".lib-result")
    page.locator(".lib-controls button").first.click()
    search.blur()
    page.keyboard.press("/")
    page.wait_for_function("document.activeElement.classList.contains('md-search__input')")
    page.keyboard.press("Escape")
    print("IME、矢印、Tab、Enter、戻る位置、サブページ、コード選択、既存の全文検索")


def calculator(page, base):
    page.goto(base + "learning-notes/cost/")
    fields = page.locator("#cost-calculator input")
    values = page.locator("#cost-calculator dd")
    assert values.all_inner_texts() == ["未計算"] * 6
    for i, value in enumerate(["200000", "200000", "10"]):
        fields.nth(i).fill(value)
    assert values.nth(0).inner_text() == "40,000,000,000"
    assert values.nth(1).inner_text() == "2,000,000"
    assert "60,206" in values.last.inner_text()
    for raw, expected in [("０", "1"), ("1", "2"), ("-1", "非負"), ("2+3", "非負"),
                          ("9"*100, "log"), ("9"*101, "100桁まで")]:
        fields.first.fill(raw)
        assert expected in values.last.inner_text(), (raw, values.last.inner_text())
    print("制約計算　空欄、20万、0、1、負数、式、巨大値、桁数上限")


def main():
    errors = []
    with server() as base, sync_playwright() as api:
        browser = api.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page(viewport={"width": 1366, "height": 768})
        page.set_default_timeout(7000)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(base) else route.abort())
        page.goto(base)
        page.wait_for_selector(".lib-filters select")
        assert page.locator(".lib-menu a").count() == 8
        assert page.locator(".lib-table tbody tr").first.bounding_box()["y"] < 730
        ranking(page)
        navigation(page, base)
        calculator(page, base)
        page.set_viewport_size({"width": 390, "height": 844})
        page.goto(base)
        page.locator(".md-header__option label:visible").first.click()
        page.wait_for_function("document.body.dataset.mdColorScheme === 'slate'")
        page.locator(".lib-search input").fill("ぐるぐる")
        page.wait_for_selector(".lib-result")
        for path in ["", "catalog/problems/", "python/bisect/", "learning-notes/cost/", "contests/ABC489-C/"]:
            if path:
                page.goto(base + path)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), path
        assert not errors, errors
        offline = browser.new_page(java_script_enabled=False)
        offline.goto(base)
        assert offline.locator("article a[href='catalog/problems/']").first.is_visible()
        offline.goto(base + "learning-notes/cost/")
        assert offline.locator("article table").first.is_visible()
        print("PC 1366×768、幅390、テーマ切替、JavaScript無効時の入口と表")
        browser.close()


if __name__ == "__main__":
    main()
