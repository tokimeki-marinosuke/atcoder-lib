"""章の中だけにある小例。見出しと本文をもう一度手で登録しない。"""
from pathlib import Path
import re

from .records import Approach, Entry


# 既存のコード例と理解確認を手法に対応付ける。リンク先は位置でなく固定アンカー。
DEMOS = {
    "bipartite-matching": "matching",
    "complexity": "total",
    "dfs-bfs-advanced": "tree cycle backtracking bipartite",
    "dfs-bfs-patterns": "reachability components grid path multi-source",
    "dfs-bfs-states": "key-state zero-one direction",
    "dynamic-programming": "dp",
    "graph-patterns": "kahn floyd",
    "segment-tree": "segment",
    "sorting": "sort",
    "string-patterns": "rle z",
    "tree-and-doubling": "doubling lca",
    "union-find": "dsu",
    "coordinate-compression": "compression",
    "hash-maps-and-sets": "hash positions",
    "interval-merging": "merging",
    "partial-updates": "partial",
    "prefix-sums-and-imos": "prefix imos rectangle",
    "sliding-window-and-counting": "sliding sum-k",
    "subsequence-counting": "subsequence",
    "tie-breaking": "tie",
    "top-two-values": "top-two",
    "01_sorting": "sort merge-sort compression",
    "02_binary_search": "binary answer-search nearest budget",
    "03_dp": "stairs dp-bag dp-interval lis",
    "04_greedy": "greedy",
    "05_graph": "bfs dfs stack dijkstra",
    "06_data_structures": "structures dsu fenwick",
    "07_math": "math sieve",
    "08_bit": "bit submask",
    "09_complexity": "prefix window",
}
DRILLS = {
    "graph-search-roadmap": "bfs grid key-state matching direction",
    "05_graph": "bfs dfs path",
    "dfs-bfs-patterns": "reachability components grid path multi-source",
    "dfs-bfs-advanced": "tree cycle backtracking bipartite",
    "dfs-bfs-modeling": "key-state",
    "dfs-bfs-states": "key-state zero-one direction",
    "dfs-bfs-transformations": "key-state",
    "bipartite-matching": "matching hopcroft",
}
MODELS = {"dfs-bfs-modeling": "reachability grid key-state matching virus"}
EXTRA = """
nearest|最も近い値|O(N log N+Q log N)|挿入位置の前と後を比べる|n/02_binary_search#demo-02-binary-search-nearest||binary
budget|予算内の最大個数|O(N+Q log N)|累積和に対して境界を探す|n/02_binary_search#demo-02-binary-search-budget||binary
dfs|再帰DFS|O(V+E)|行きと帰りの順番を追う|n/05_graph#demo-05-graph-dfs||bfs
stack|反復DFS|O(V+E)|再帰と同じ順序を再現|n/05_graph#demo-05-graph-stack||dfs
sieve|素数表と組合せ|篩 O(N log log N)・階乗 O(N)|篩と合同式を前計算|n/07_math#demo-07-math-sieve||math
submask|部分集合の列挙|O(2^K) 回の更新|立ったKビットからさらに選ぶ|n/08_bit#demo-08-bit-submask||bit
virus|距離で辺を作る|O(N²)|感染者の近くの人を調べる|a/dfs-bfs-modeling#model-dfs-bfs-modeling-virus||abc304-c
"""
COSTS = {
    "demo-06-data-structures-structures": "平均 O(N)",
    "demo-06-data-structures-dsu": "O(N+Q α(N))",
    "demo-06-data-structures-fenwick": "O(N+Q log N)",
    "demo-07-math-math": "O(√a+log min(a,b))",
    "demo-07-math-sieve": "O(N log log(N+2)+log p)",
    "demo-02-binary-search-binary": "O(N log N)（整列込み）",
    "demo-partial-updates-partial": "O(N+K)",
    "demo-tie-breaking-tie": "O(N log N)",
    "demo-union-find-dsu": "O((N+M) α(N))",
    "demo-segment-tree-segment": "O(N+Q log N)",
    "demo-tree-and-doubling-lca": "O((N+Q) log N)",
    "demo-09-complexity-window": "O(N)",
    "demo-03-dp-dp-bag": "O(NW)",
    "drill-graph-search-roadmap-direction": "歩数・方向 O(HW)、割当 O(HW√(HW))",
}

# 同じ手法の練習では、どの前提が崩れるかを共通の注意点として表示する。
TRAPS = {
    "answer-search": "真と偽が何度も切り替わると使えない",
    "backtracking": "別経路のため、帰るときに経路上の印を外す",
    "bfs": "発見してキューに入れた時点で印を付ける",
    "binary": "検索前に整列。末尾の挿入位置を参照しない",
    "bipartite": "奇数長の閉路は2色に塗れない。全成分を調べる",
    "bit": "空集合を飛ばさない。負数があると途中で打ち切れない",
    "budget": "負の費用が混ざると累積和が整列順にならない",
    "components": "辺のない1頂点も1成分",
    "compression": "同値は同順位。元の距離は保存されない",
    "cycle": "探索済みと現在探索中を区別する。自己ループも閉路",
    "dfs": "深い鎖では再帰の深さが頂点数に比例する",
    "dijkstra": "負辺があると最小の仮距離を確定できない",
    "direction": "同じ座標でも向きで次に払う費用が変わる",
    "doubling": "K=0 なら移動しない。最大Kから表の段数を決める",
    "dp": "0番目を求める入力で1番目の領域を忘れない",
    "dp-bag": "0/1では容量を降順にし、同じ品を二度使わない",
    "dp-interval": "短い区間を先に埋め、両端以外を分割位置にする",
    "dsu": "同じ根を再び結んでも成分数は減らない",
    "fenwick": "外部の0番を内部の1番へずらす",
    "floyd": "経由点のループが最も外側",
    "greedy": "半開区間は端の一致が可。閉区間の仕事は不可",
    "grid": "上下左右で盤外へ行く前に範囲を確認する",
    "hash": "同じ人を2回選ばず、左右を入れ替えた組も重ねない",
    "hopcroft": "全頂点から毎回DFSすると密な大入力で遅い",
    "imos": "右端Nで引くために末尾にも領域を取る",
    "kahn": "取り出せた数がV未満なら有向閉路がある",
    "key-state": "鍵や残りジャンプの有無も訪問済みのキーに含める",
    "lca": "深さをそろえてから祖先を比較する。両端が同一なら距離0",
    "lis": "狭義増加と広義増加で同値を置く側が違う",
    "matching": "前の探索の印を使い回すと組み替えを見落とす",
    "math": "1の素因数は空。最後に残った素数を落とさない",
    "merge-sort": "同値で左を優先すると安定性を保てる",
    "merging": "包含される短い区間で右端を縮めない",
    "multi-source": "全始点を距離0にしてから取り出す",
    "nearest": "境界0と末尾では左右の片方しか使えない",
    "partial": "減る候補があると変更先だけで最大を決められない",
    "path": "始点と終点が同じなら距離0、経路は1頂点",
    "positions": "右端を含むかで使う境界を変える",
    "prefix": "先頭の0を用意し、半開区間の右端から左端を引く",
    "reachability": "始点に最初から印を付ける",
    "rectangle": "二重に引いた左上を足し戻す",
    "rle": "文字が変わらないまま終わった最後の連続部分も記録する",
    "segment": "空区間の結果を演算の単位元にする",
    "sieve": "0と1は素数でない。階乗を逆元にする範囲に注意",
    "sliding": "左から外した要素の出現数を減らす",
    "sort": "全体を降順にすると同点時の番号まで逆になる",
    "stack": "再帰と同じ列を得るには次に調べる辺も持つ",
    "stairs": "何もしていない開始位置は1通り",
    "structures": "異なる値の数と総要素数を区別する",
    "submask": "0を出力してから止める。続けると元の集合に戻る",
    "subsequence": "同じ文字の二重使用を防ぐため目標側を逆順に回す",
    "sum-k": "K=0で空区間を数えないよう現在値の登録は照会後",
    "tie": "全員同点の場合にどの番号を出すか決める",
    "top-two": "同じ最大値の別の人も次点になり得る",
    "total": "各グループを全件再走査していないか合計する",
    "tree": "子の探索が終わる前に部分木サイズを確定しない",
    "virus": "初期感染者から遠い人にも感染が連鎖する",
    "window": "負数で和が戻ると右端を進めるだけでは足りない",
    "z": "区切りが元の文字列内にも出ると境界をまたいでしまう",
    "zero-one": "最初の発見後も距離が縮む。等しい時の再登録は不要",
}
SPACES = {
    "O(V)／O(V+E)": "dfs stack bfs backtracking bipartite components cycle kahn matching multi-source path reachability",
    "O(V+E)／O(V+E)": "hopcroft dijkstra zero-one",
    "O(HW)／O(HW)": "direction grid key-state rectangle",
    "O(N log(K+2))／O(N log(K+2))": "doubling",
    "O(N log N)／O(N log N)": "lca",
    "O(1)／O(N)": "bit window top-two",
    "O(1)／O(1)": "answer-search submask",
    "O(V²)／O(V²+E)": "floyd",
    "O(N²)／O(N²)": "dp-interval",
    "O(W)／O(N+W)": "dp-bag",
    "O(log a)／O(log a)": "math",
    "O(M)／O(N+M)": "subsequence",
    "O(N+M)／O(N+M)": "total z",
    "O(N+K)／O(N+K)": "partial",
}
SPACE = {name: cost for cost, names in SPACES.items() for name in names.split()}


def examples(root, by_id, pages):
    for page in sorted(pages):
        stem = Path(page).stem
        text = (root / page).read_text(encoding="utf-8")
        for prefix, group in [("demo", DEMOS), ("drill", DRILLS), ("model", MODELS)]:
            for method in group.get(stem, "").split():
                key = f"{prefix}-{stem.replace('_', '-')}-{method}"
                block = text.split(f'<a id="{key}"></a>')[1].strip()
                heading = re.search(r"^(?:#{2,4} |\*\*)(.+?)\**$", block, re.M)[1]
                ref = by_id[method]
                time = COSTS.get(key, ref.main.time)
                yield Entry(key, "問題", heading, f"{page}#{key}", ref.summary,
                            [Approach(ref.title, time, ref.main.level)], "教材の小例",
                            related=[method], context=ref.title, first=ref.summary,
                            trap=TRAPS[method], space=SPACE.get(method, "O(N)／O(N)"))
