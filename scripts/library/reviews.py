"""本人の記録がある大会と、個別解説への案内を区別する。"""
from .records import Entry, Approach

HEADINGS = {
    "abc489-review": ("ABC489", "本番での気づき・順位表を見て戻ったCとDの次の一手", "本番"),
    "abc487-review": ("ABC487", "終了判定、偶奇、余りの周期を別々に復習", "本番"),
    "abc484-review": ("ABC484", "1枚の移動と中央の不一致を検証", "個別解説"),
    "abc483-review": ("ABC483", "辞退の影響がある票だけを更新して戻す", "個別解説"),
    "abc350-review": ("ABC350", "値の現在位置と目的地を区別して交換する", "問題練習"),
    "abc304-review": ("ABC304", "直接感染から二次感染へ探索を広げる", "問題練習"),
    "abc284-review": ("ABC284", "根を結び、成分が減った回数を数える", "問題練習"),
    "abc240-review": ("ABC240", "ジャンプで前後の配列を切り替える位置", "問題練習"),
    "abc231-review": ("ABC231", "毎回の走査を境界の取得に変える", "問題練習"),
    "abc213-review": ("ABC213", "行と列の値を別々の順位に置き換える", "問題練習"),
    "paiza-review": ("paiza", "温度の同時更新、LOVEの途中経過、タイルの割当", "個別解説"),
}


def reviews(problems):
    for key, (name, summary, context) in HEADINGS.items():
        members = [p for p in problems if p.review == key]
        path = "contests/ABC489.md" if key == "abc489-review" else "catalog/reviews.md#" + key
        yield Entry(key, "振り返り", name + "　振り返り", path, summary,
                    [Approach(p.title.split("　")[0], p.main.time, p.main.level) for p in members],
                    members[0].source, ["順位表", "焦り", "補完", "本番"] if key == "abc489-review" else [],
                    [p.id for p in members], context=context)
