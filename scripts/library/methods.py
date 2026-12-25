"""解法と章内の例題。先頭の一文字は既存のディレクトリの略記。"""
from .records import Approach, Entry
from .examples import EXTRA

FOLDERS = {"a": "algorithms", "n": "learning-notes", "t": "techniques"}
BASIC = """
cost|制約と計算量の一覧|走査 O(NQ)・準備後 O(Q log N)|20万の積と前処理、空間を比較|n/cost|NQ NX 20万 O(NlogN) 計算量 制約|abc489-c abc489-d
debug|WA・TLE・REを直す|走査 O(N)・二重 O(N²)|添字・初期化・反例・総回数|n/debug|WA TLE RE 境界ミス|cost
count|条件を満たす数|O(N)|何個か聞かれたら1回走査|n/basics#count|何個 走査 以下の個数|py-sum abc231-c
maximum|一番大きい値|O(N)|全体の最大から上位K個へ|n/basics#maximum|一番大きい 最大|py-max
pairs|2人を選ぶ|O(N²) → 平均 O(N)|和がXの異なる添字を過去の頻度で数える|n/basics#pairs|候補を絞る ペア 2人|py-get
frequency|種類ごとの数|平均 O(N)|同じ入力で配列・辞書・Counterを比較|n/basics#frequency|頻度配列 種類ごと 辞書|py-counter py-defaultdict
range-sum|区間の合計|O(NQ) → O(N+Q)|同じ値を何回足し直すか|n/basics#sum|区間和|prefix
add|区間に加算|O(NQ) → O(N+Q)|最後にだけ読むなら差分に記録|n/basics#add|まとめて更新|imos
window|連続区間の条件|O(N²) → O(N)|負数で和の単調性が崩れる|n/basics#window|連続 しゃくとり|sliding
interval-overlap|予約の重なり|比較 O(1)・整列 O(N log N)|会議の端点、空き部屋・仕事選択と和集合の違い|n/basics#interval|会議 予約 空き部屋 半開区間 閉区間|abc489-c paiza-work merging
functional|関数グラフ|1人 O(K)・閉路抽出 O(N)|部屋の一斉移動と交換、合流と閉路の違い|n/basics#move|ぐるぐる 部屋 一斉移動 交換 希望者ゼロ 4と5を消す|abc488-d abc489-d
walk|たどり着けるか|O(V+E)|隣を列挙し訪問管理|n/basics#walk|移動 訪問済み|bfs
choices|選ぶ・選ばない|O(N·2^N) → O(NX)|選択を列挙し同じ続きをまとめる|n/basics#choices|部分和|dp-jump
answer-search|答えの二分探索|O(log U) 回の判定|最大の可否を判定する|n/basics#answer|答えで二分探索 単調性|abc146-c
dp-jump|二択から作るDP|O(NX)|ジャンプでちょうどX。次の配列へ更新する|n/dp-practice#jump|DP 配列 更新 ちょうどX ジャンプ 二択|abc240-c
dp-table|配るDP・もらうDP|O(NX)|到達表のどこを起点にするか|n/dp-practice#table|DP 配列 更新|dp-jump
dp-ways|通り数DP|O(NX)|同じ位置の経路数を足す|n/dp-practice#ways|何通り|paiza-b185
dp-min|最小費用DP|O(NX)|不可能は無限大、起点0|n/dp-practice#minimum|最小費用|abc099-c
dp-skip|部分和DP|O(NX)|スキップを残して選択を任意にする|n/dp-practice#skip|選ばなくてもよい|bit
common|頻出技術の選択表|走査 O(N)・整列 O(N log N)|問題文と更新の有無から選ぶ|a/common-techniques||cost
order|学習ノートの順序|走査 O(N)・探索 O(log N)|計算量からbit演算まで|n/README||common
course|茶色から緑色へ|累積 O(N)・圧縮 O(N log N)|辞書・圧縮・累積・探索の使い分け|n/brown-to-green||hash
total|二重ループの総和|O(N+M)|票のグループの長さを合計|a/complexity|計算回数|abc483-c
estimates|計算量の見積もり|区間和 O(N+Q)・窓 O(N)|制約とコピーの負担|n/09_complexity||cost
sort|ソート|O(N log N)|複数条件の順位をタプルで表す|a/sorting|順位 安定|py-sorted
swap-sorting|数列の並べ替え・最小交換回数|順列 O(N)・ソート込み 平均 O(N log N)|交換操作を出力し、任意の目標配列へ最小回数で変換|t/swap-sorting|ソート 並べ替え 交換 swap 最小交換 交換回数 順列 穴あき順列 逆引き 逆引き辞書 添字 index 位置管理 値から位置 辞書 dict サイクル 巡回置換 cycle decomposition ABC350 ABC350-C Sort|abc350-c inverse-positions py-swap
inverse-positions|逆引き辞書・リストと位置管理|構築 平均 O(N)・参照 平均 O(1)|値から添字を引き、交換と一緒に位置を更新する|t/inverse-positions|逆引き 逆引き辞書 逆引きリスト 添字 index 位置管理 値から位置 辞書 dict swap 重複|swap-sorting py-swap py-enumerate
merge-sort|マージソート|O(N log N)|半分ずつ整列し併合|n/01_sorting#merge-sort||sort
binary|二分探索|各 O(log N)|昇順配列の境界4パターン|n/02_binary_search|bisect|py-bisect-right
dp|動的計画法・フィボナッチ|O(N)|隣り合う2項から次を作る|a/dynamic-programming|DP|dp-jump
stairs|階段DP|O(N)|最後の一歩で分けて経路を数える|n/03_dp#stairs||abc129-c
greedy|区間貪欲・交換法|O(N log N)|半開区間なら接してよい。閉区間の仕事と比較|n/04_greedy|貪欲法 paiza 仕事 タスクスケジューリング|paiza-work
structures|データ構造|辞書 平均 O(1)・ヒープ O(log N)|繰り返す操作から選ぶ|n/06_data_structures||py-heap
math|整数数学|試し割り O(√N)・篩 O(N log log N)|素因数・合同式・組合せ|n/07_math||py-gcd
bit|bit全探索|O(N·2^N)|部分集合と部分集合和|n/08_bit|ビット|dp-skip
top-two|上位2要素|O(N)|最大を除くときの次点を持つ|t/top-two-values||abc483-c
partial|差分更新と復元|O(N+M)（選挙）|票の変更先だけを比較する|t/partial-updates||abc483-c
tie|同点処理|数値2項の比較 O(1)|同票なら小さい番号を優先|t/tie-breaking||abc483-c
prefix|累積和|O(N+Q)|左端までの合計を引く|t/prefix-sums-and-imos#prefix|区間和|prediction-d
imos|いもす法|O(N+Q)|区間加算を両端の更新へ|t/prefix-sums-and-imos#imos|差分 イルミネーション 反転|prediction-c
hash|連想配列と集合|平均 O(N)|同じ値を選ぶ2要素の組数|t/hash-maps-and-sets|頻度表|py-get
compression|座標圧縮|O(N log N)|巨大な座標を順位へ変換|t/coordinate-compression||abc213-c
merging|区間マージ|O(N log N)|予約の和集合と被覆長|t/interval-merging||interval-overlap
sliding|しゃくとり法|平均 O(N)|重複しない最長の連続区間|t/sliding-window-and-counting||window
roadmap|探索の練習順|BFS O(V+E)・迷路 O(HW)|Level 1から5までの自作演習|n/graph-search-roadmap||bfs
model|問題文からグラフへ|道 O(V+E)・迷路 O(HW)|頂点・辺・状態を決める|a/dfs-bfs-modeling||roadmap
transform|探索コードの変形|到達 O(V+E)・迷路 O(HW)|距離、親、状態を足す行|a/dfs-bfs-transformations||model
bfs|BFS・DFSの基本|O(V+E)|キューとスタックを手で追う|n/05_graph|幅優先探索 深さ優先探索|py-deque
reachability|到達可能性|O(V+E)|始点から最後の頂点へ|a/dfs-bfs-patterns#reachability||bfs
components|連結成分|O(V+E)|未訪問から始める回数|a/dfs-bfs-patterns#components||abc284-c
grid|グリッド探索|O(HW)|迷路で壁を避けて移動|a/dfs-bfs-patterns#grid||abc088-d
path|経路復元|O(V+E)|初回発見時の親をたどる|a/dfs-bfs-patterns#path||bfs
multi-source|複数始点BFS|O(V+E)|最寄りの店や火元からの距離|a/dfs-bfs-patterns#multi-source||paiza-b178
"""
ADVANCED = """
dp-bag|ナップサックDP|O(NW)|最大価値、個数制限による更新方向|n/dp-practice#bag|01ナップサック|abc153-e
dp-value|価値DP|O(NV)|価値合計ごとの最小重量に軸を替える|n/dp-practice#value|価値合計 容量が大きい|dp-bag
dp-last|直前の行動を残すDP|O(NA²)|同じ行動を続けない|n/dp-practice#last||dp-jump
dp-parent|DPの復元|O(NX)|遷移元を保存して選択を逆にたどる|n/dp-practice#parent||dp-jump
dp-memo|メモ化再帰|O(NX)|必要な状態から二択を掘る|n/dp-practice#memo||dp-jump
dp-grid|グリッドDP|O(HW)|上と左から経路数を集める|n/dp-practice#grid||grid
dp-string|文字列DP・LCS|O(NM)|接頭辞の共通部分列の最長長|n/dp-practice#string||subsequence
dp-interval|区間DP|O(N³)|短い区間から併合費用を求める|n/03_dp#interval-dp||dp-jump
dp-bit|bit DP|O(N²·2^N)|訪問集合と終点の最短経路|n/dp-practice#bit||bit
dp-scale|DPの制約を変える|二択 O(2^N)・表 O(NX)|疎な状態と半分全列挙|n/dp-practice#scale|価値合計 容量が大きい|dp-value cost
lis|最長増加部分列|O(N log N)|長さごとの末尾最小値|n/03_dp#method-lis|LIS|py-bisect-left
subsequence|部分列の数え上げ|O(NM)|目標M文字を後ろから更新|t/subsequence-counting||paiza-b185
rectangle|2次元累積和|O(HW+Q)|長方形を4隅で計算|t/prefix-sums-and-imos#rectangle||prefix
sum-k|和がKの連続区間数|平均 O(N)|負数があっても過去の累積和を探せる|t/sliding-window-and-counting#sum-k||py-get
positions|出現位置の逆引き|平均 O(N+Q log N)|区間内の指定値の個数|t/hash-maps-and-sets#positions||binary
segment|セグメント木|構築 O(N)・各 O(log N)|1点変更と区間最小値|a/segment-tree||fenwick
fenwick|Fenwick木|各 O(log N)|1点加算と区間和|n/06_data_structures#method-fenwick|BIT|practice2-b
dsu|Union-Find|各償却 O(α(N))|根を結合し成分を数える|a/union-find|DSU|abc284-c
reverse-dsu|辺削除と逆順処理|O(N+M α(N))|削除を逆再生して追加する|a/union-find#reverse-dsu||abc120-d abc229-e abc264-e
rollback|Rollback Union-Find|各結合 O(log N)|履歴で変更を戻す考え方|a/union-find#rollback||dsu
kahn|トポロジカルソート|O(V+E)|入次数0から依存順に処理|a/graph-patterns#kahn|Kahn法 希望者ゼロ 4と5を消す|abc489-d
floyd|Warshall–Floyd|O(V³)|中継点を順に解禁する全点対距離|a/graph-patterns#floyd||bfs
kruskal|Kruskal法|O(V+E log E)|辺を安い順に加えて全頂点を結ぶ|a/graph-patterns#method-kruskal||dsu
doubling|ダブリング|準備 O(N log(K+2))|K回後の移動先|a/tree-and-doubling#doubling||abc488-d
lca|最小共通祖先|準備 O(N log N)・各 O(log N)|木の距離を共通祖先で計算|a/tree-and-doubling#method-lca|LCA|tree
rle|ランレングス圧縮|O(N)|同じ文字の連続を数える|a/string-patterns#rle||py-count
z|Z-algorithm|O(N+M)|パターンの全出現位置|a/string-patterns#z||py-find
tree|木のDFS|O(V+E)|子の終了後に部分木を集計|a/dfs-bfs-advanced#tree||abc138-d
cycle|3色DFS|O(V+E)|探索中へ戻る有向閉路を発見|a/dfs-bfs-advanced#cycle||functional
backtracking|バックトラッキング|O(探索木の辺走査総数)|単純経路を全列挙し印を戻す|a/dfs-bfs-advanced#backtracking||walk
bipartite|二部グラフ判定|O(V+E)|隣を反対の色で塗る|a/dfs-bfs-advanced#bipartite||matching
key-state|鍵付き状態BFS|鍵1個 O(HW)|同じ場所を鍵の有無で分ける|a/dfs-bfs-states#key-state||abc487-c
zero-one|0-1 BFS|O(V+E)|無料移動を先に処理|a/dfs-bfs-states#zero-one||py-deque
direction|方向つき探索|O(HW)|曲がる回数を最小にする|a/dfs-bfs-states#direction-state||zero-one
dijkstra|Dijkstra法|O((V+E) log V)|非負重みの単純グラフで最短距離|n/05_graph#method-dijkstra||py-heap
matching|二部マッチング|O(V(E+1))|増加道で組み替える|a/bipartite-matching#basic-matching||paiza-s082
hopcroft|Hopcroft–Karp法|O((V+E)√V)|層を使って複数の増加道を探す|a/bipartite-matching#hopcroft-karp||paiza-s082
"""


def methods():
    for level, rows in [("基本", BASIC), ("応用", ADVANCED + EXTRA.strip())]:
        for row in rows.strip().splitlines():
            key, name, time, summary, dest, aliases, related = row.split("|")
            folder, _, page = dest.partition("/")
            slug, mark, anchor = page.partition("#")
            path = f"{FOLDERS[folder]}/{slug}.md{mark}{anchor}"
            yield Entry(key, "解法", name, path, summary, [Approach(name, time, level)],
                        aliases=aliases.split(), related=related.split())
