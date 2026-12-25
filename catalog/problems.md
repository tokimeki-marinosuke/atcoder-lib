# 過去問を探す

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

検索の言い換えと注意点は編集上の補足。解答ファイルや練習リンクだけから参加・提出・ACを推定しません。自作予想と教材の小例は公式の問題数に含めません。

N は要素・人数、Q は質問数、K は種類・選択数、X は目標値、U は値域上限。H×W は盤面、V と E は頂点・辺、M はもう一方の列や辺・票の数。個別の定義は各問題を参照。

[問題ごとの解法と空間](notes.md) · [大会別](reviews.md) · [自作予想](#predictions) · [教材の小例](#examples)

<a id="atcoder"></a>

## AtCoder（54件）

[ABC489](#contest-abc489) · [ABC488](#contest-abc488) · [ABC487](#contest-abc487) · [ABC484](#contest-abc484) · [ABC147](#contest-abc147) · [ABC088](#contest-abc088) · [ABC085](#contest-abc085) · [PRACTICE2](#contest-practice2)

|出典・問題名|時間（比較用 → 主解）|主な内容・検索語|主要解法|復習|
|---|---|---|---|---|
|<a id="contest-abc489"></a>[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)|全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)|各室に予約が1件。会議中ずっと空いている部屋の数 ／ 489C・会議・予約・空き部屋・空き時間・空室・会議室・常に空いている・ずっと空いている・端点|半開区間・二分探索|[ABC489　振り返り](../contests/ABC489.md)|
|[ABC489 D　Christmas Wish Exchange](../contests/ABC489-D.md)|全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)|プレゼントの希望先は各人一つ。希望どおり交換できる最大人数 ／ 489D・交換・希望者ゼロ・4と5を消す・誰も選ばない・ぐるぐる回る・閉路・希望者・プレゼント|関数グラフ・入次数|[ABC489　振り返り](../contests/ABC489.md)|
|<a id="contest-abc488"></a>[ABC488 A　AB](notes.md#abc488-a)|O(1)|2文字ずつの文字列。順に選んでUを作れるか|所属判定|[一手・注意点](notes.md#abc488-a)|
|[ABC488 B　Abstract](notes.md#abc488-b)|平均 O(N)|英小文字が重複。各文字を一度だけ出力|集合|[一手・注意点](notes.md#abc488-b)|
|[ABC488 C　Swap to Gather 2](notes.md#abc488-c)|O(N)|離れた1を交換してかたまりにする。最小交換回数|固定長の窓|[一手・注意点](notes.md#abc488-c)|
|[ABC488 D　Moving Rooms](../contests/ABC488-D.md)|全員のリストを移す O(N²) → 関数グラフ・ダブリング O(N log N)|部屋の全員が一斉移動。いつか同じ場所に集まる組数 ／ 部屋・部屋を移動・一斉移動・ぐるぐる・同じ場所・部屋移動・extend・配列をまとめる|関数グラフ・ダブリング|[一手・注意点](notes.md#note-abc488-d)|
|[ABC488 E　High Average Segments](notes.md#abc488-e)|O(N log N log U)|連続区間の平均。小さい方からK番目の床|二分探索・Fenwick木|[一手・注意点](notes.md#abc488-e)|
|[ABC488 F　Visible Numbers](notes.md#abc488-f)|平均 O(N)|表裏を選ぶカード。見える種類数の二乗の期待値|指示変数・辞書|[一手・注意点](notes.md#abc488-f)|
|[ABC488 G　Simple Math ?](notes.md#abc488-g)|O(TN) 回の isqrt|平方根の倍数。床の総和|小例用の全走査（大入力不可）|[一手・注意点](notes.md#abc488-g)|
|<a id="contest-abc487"></a>[ABC487 A　Inch](notes.md#abc487-a)|O(1)|インチとセンチ。身長比較|整数比較|[一手・注意点](notes.md#abc487-a)|
|[ABC487 B　D/vided by 2](../contests/ABC487-B.md)|逐次加算 O(1)（最大8枚） → 等比数列 O(1)（最大8枚）|半分ずつ減るパン。満足度が目標以上になる最初の枚数 ／ パン・半分・終了判定・ループ不変条件|等比数列|[ABC487　振り返り](reviews.md#abc487-review)|
|[ABC487 C　Melonpan](../contests/ABC487-C.md)|O(N²)|交互に硬さを変えて上下左右に移動。端から端まで食べる最小マス数 ／ メロンパン・偶奇|BFS|[ABC487　振り返り](reviews.md#abc487-review)|
|[ABC487 D　Two stamps](notes.md#abc487-d)|平均 O(N+M)|図形を平行移動して2回まで押す。目標集合を作れるか|集合比較|[一手・注意点](notes.md#abc487-d)|
|[ABC487 E　D//v//sible](../contests/ABC487-E.md)|O(A+B+log(pK))|9を並べた整数の割り切れ方。A の倍数で B の倍数でない K 番目の桁数 ／ 桁数・余りの周期|周期・二分探索|[ABC487　振り返り](reviews.md#abc487-review)|
|[ABC487 F　Uninchet](notes.md#abc487-f)|O(N log N)|頂点で一度にK辺まで塗る。木全体の最小費用|木DP|[一手・注意点](notes.md#abc487-f)|
|[ABC487 G　D///v///s///ble](notes.md#abc487-g)|O(N·2^N log U)|倍数の位置に必要な個数を置く。最短の長さ|部分集合と二分探索|[一手・注意点](notes.md#abc487-g)|
|<a id="contest-abc484"></a>[ABC484 A　Chocolate Bar Count](notes.md#abc484-a)|O(1)|板チョコの行と列を取る。残る片数|積|[一手・注意点](notes.md#abc484-a)|
|[ABC484 B　Nineball](notes.md#abc484-b)|O(K)|卓上にK個の球。次に狙う番号|最小値|[一手・注意点](notes.md#abc484-b)|
|[ABC484 C　Move One Card](../contests/C-Move-One-Card.md)|O(N)|カードを1枚抜いて挿す。AをBにできるか ／ カード・移動・fir・fin|不一致区間|[ABC484　振り返り](reviews.md#abc484-review)|
|[ABC484 D　Move One Card Left](../techniques/count-distinct-left-moves.md)|全配列生成 O(N³) → 代表選択・頻度 O(N)|カード1枚を元か左に挿す。異なる結果の列の数 ／ 左移動・代表・正規化|代表選択・頻度|[一手・注意点](notes.md#note-abc484-d)|
|[ABC483 C　Second Choice Election](../contests/ABC483-C.md)|O(N+M)|1人が選挙を辞退。候補ごとの当選者 ／ 辞退・投票・選挙|差分更新・上位2人|[ABC483　振り返り](reviews.md#abc483-review)|
|[ABC350 C　Sort](../contests/ABC350-C.md)|逆引き辞書＋ソート 平均 O(N log N) → 逆引きリスト O(N) → 巡回置換 O(N)|1〜Nの順列で任意の2位置を交換。昇順にする交換操作を出力 ／ 350C・ソート・並べ替え・swap・最小交換・交換回数・順列・サイクル|巡回置換|[ABC350　振り返り](reviews.md#abc350-review)|
|[ABC304 C　Virus](../contests/ABC304-C.md)|O(N²)|人から人へ距離以内で感染。最後に感染した人の判定 ／ 感染・ウイルス|BFS|[ABC304　振り返り](reviews.md#abc304-review)|
|[ABC284 C　Count Connected Components](../contests/ABC284-C.md)|DFS/BFS O(N+M) → Union-Find O(N+M α(N))|無向グラフに孤立点もある。連結成分の数 ／ 孤立・連結成分|Union-Find|[ABC284　振り返り](reviews.md#abc284-review)|
|[ABC264 E　Blackout 2](notes.md#abc264-e)|O(V+(E+Q) α(V))|送電線の切断。給電中の都市数|逆順Union-Find|[一手・注意点](notes.md#abc264-e)|
|[ABC240 C　Jumping Takahashi](../contests/ABC240-C.md)|二択の列挙 O(2^N) → 集合で到達位置だけ保持 平均 O(Σ 到達数) → 到達可能性DP O(NX)|各回必ず二択でジャンプ。ちょうどXに着けるか ／ ジャンプ・ちょうどX・二択・DP・配列・更新・次の配列|到達可能性DP|[ABC240　振り返り](reviews.md#abc240-review)|
|[ABC231 C　Counting 2](../contests/ABC231-C.md)|毎回走査 O(NQ) → ソート・二分探索 O((N+Q) log N)|身長の下限が何度も変わる。指定値以上の人数 ／ 身長・以上の個数|ソート・二分探索|[ABC231　振り返り](reviews.md#abc231-review)|
|[ABC229 E　Graph Destruction](notes.md#abc229-e)|O(N+M α(N))|頂点が順に消える。削除後の成分数|逆順Union-Find|[一手・注意点](notes.md#abc229-e)|
|[ABC213 C　Reorder Cards](../contests/ABC213-C.md)|O(N log N)|カードのない行と列を消す。残った座標を元の順で出す ／ 空行・空列・巨大座標|座標圧縮|[ABC213　振り返り](reviews.md#abc213-review)|
|[ABC160 E　Red and Green Apples](notes.md#abc160-e)|O(N log N)|色を選べるリンゴ。おいしさの最大和|交換法|[一手・注意点](notes.md#abc160-e)|
|[ABC156 D　Bouquet](notes.md#abc156-d)|O(a+b+log N+log P)|花束から2種類の本数を除く。許された選び方|組合せ|[一手・注意点](notes.md#abc156-d)|
|[ABC153 E　Crested Ibis vs Monster](notes.md#abc153-e)|O(NH)|魔法を何度でも使う。体力Hを削る最小消費|無制限DP|[一手・注意点](notes.md#abc153-e)|
|<a id="contest-abc147"></a>[ABC147 C　HonestOrUnkind2](notes.md#abc147-c)|O(N²·2^N)|人々の証言。矛盾しない正直者の最大数|bit全探索|[一手・注意点](notes.md#abc147-c)|
|[ABC147 D　Xor Sum 4](notes.md#abc147-d)|O(NB)|全ペアの排他的論理和。XORの合計|ビット集計|[一手・注意点](notes.md#abc147-d)|
|[ABC146 C　Buy an Integer](notes.md#abc146-c)|O(log U) 回の判定|桁数にも料金がかかる。予算以内の最大整数|答えの二分探索|[一手・注意点](notes.md#abc146-c)|
|[ABC142 C　Go to School](notes.md#abc142-c)|O(N)|到着順が生徒ごとに分かる。来た順の番号|逆引き|[一手・注意点](notes.md#abc142-c)|
|[ABC141 D　Powerful Discount Tickets](notes.md#abc141-d)|O(N+M log N)|N品にM枚の割引券。会計の最小値|ヒープ|[一手・注意点](notes.md#abc141-d)|
|[ABC138 D　Ki](notes.md#abc138-d)|O(N+Q)|部分木ごとに加点。全頂点の累計|木の探索|[一手・注意点](notes.md#abc138-d)|
|[ABC132 C　Divide the Problems](notes.md#abc132-c)|O(N log N)|難易度を同数ずつに分割。境界の選び方|ソート|[一手・注意点](notes.md#abc132-c)|
|[ABC130 D　Enough Array](notes.md#abc130-d)|O(N)|正の数が続く。和がK以上の連続区間数|しゃくとり|[一手・注意点](notes.md#abc130-d)|
|[ABC129 C　Typical Stairs](notes.md#abc129-c)|O(N+M)|壊れた階段。N段目への登り方|階段DP|[一手・注意点](notes.md#abc129-c)|
|[ABC128 C　Switches](notes.md#abc128-c)|O(2^N NM)|N個のスイッチとM個の電球。全点灯になる操作数|bit全探索|[一手・注意点](notes.md#abc128-c)|
|[ABC127 D　Integer Cards](notes.md#abc127-d)|O((N+M) log(N+M))|カードを高い数に交換。総和の最大値|貪欲法|[一手・注意点](notes.md#abc127-d)|
|[ABC120 D　Decayed Bridges](notes.md#abc120-d)|O(N+M α(N))|橋が順番に落ちる。行き来できない島ペア数|逆順Union-Find|[一手・注意点](notes.md#abc120-d)|
|[ABC099 C　Strange Bank](notes.md#abc099-c)|O(N log N)|1と6・9のべきで引き出す。N円を作る最少回数|最小化DP|[一手・注意点](notes.md#abc099-c)|
|<a id="contest-abc088"></a>[ABC088 B　Card Game for Two](notes.md#abc088-b)|O(N log N)|2人で交互にカードを取る。最適な得点差|降順ソート|[一手・注意点](notes.md#abc088-b)|
|[ABC088 D　Grid Repainting](notes.md#abc088-d)|O(HW)|迷路で余った白マスを塗る。残せる経路以外の最大マス数|BFS|[一手・注意点](notes.md#abc088-d)|
|<a id="contest-abc085"></a>[ABC085 C　Otoshidama](notes.md#abc085-c)|O(N²)|3種類の紙幣。合計額とN枚を満たす内訳|全探索|[一手・注意点](notes.md#abc085-c)|
|[ABC085 D　Katana Thrower](notes.md#abc085-d)|O(N log N)|刀で斬るか投げる。敵を倒す最小手数|貪欲法|[一手・注意点](notes.md#abc085-d)|
|[ABC084 D　2017-like Number](notes.md#abc084-d)|O(X log log X+Q)|特殊な奇素数へのQ問。範囲内の個数|篩・累積和|[一手・注意点](notes.md#abc084-d)|
|[ABC070 C　Multiple Clocks](notes.md#abc070-c)|O(N log A)|周期の違う時計。同時に鳴る最初の正の時刻|最小公倍数|[一手・注意点](notes.md#abc070-c)|
|[ABC061 C　Big Array](notes.md#abc061-c)|O(N log N)|同じ値が何個も並ぶ。K番目の値|ソート・累積個数|[一手・注意点](notes.md#abc061-c)|
|<a id="contest-practice2"></a>[PRACTICE2 A　Disjoint Set Union](notes.md#practice2-a)|O(N+Q α(N))|辺追加と質問。2点が連結か|Union-Find|[一手・注意点](notes.md#practice2-a)|
|[PRACTICE2 B　Fenwick Tree](notes.md#practice2-b)|O((N+Q) log N)|点加算と半開区間。都度の和|Fenwick木|[一手・注意点](notes.md#practice2-b)|

<a id="paiza"></a>

## paiza（4件）

|出典・問題名|時間（比較用 → 主解）|主な内容・検索語|主要解法|復習|
|---|---|---|---|---|
|[paizaの森 B相当　タスクスケジューリング](../contests/paiza-scheduling.md)|O(N log N)|両端を含む仕事の時間割。重ならない仕事の最大件数 ／ paiza・仕事・タスクスケジューリング・時間割・閉区間|区間貪欲|[一手・注意点](notes.md#note-paiza-work)|
|[paiza B178　温度分布マップ](../contests/paiza-B178.md)|同時更新 O(NM(N+M)) → 多始点BFS O(NM)|センサーから温度を同時に伝える。各マスの確定温度 ／ 温度・同時更新|多始点BFS|[paiza　振り返り](reviews.md#paiza-review)|
|[paiza B185　L・O・V・E](../contests/paiza-B185.md)|位置の全探索 O(N⁴) → 部分列DP O(N)|文字を飛ばしてLOVEを作る。位置の選び方の総数 ／ LOVE・部分列|部分列DP|[paiza　振り返り](reviews.md#paiza-review)|
|[paiza S082　タイルの敷き詰め](../contests/paiza-S082.md)|O(HW√(HW))|空きマスに2マスのタイルを置く。重ならない最大配置 ／ タイル・敷き詰め|二部マッチング|[paiza　振り返り](reviews.md#paiza-review)|

<a id="predictions"></a>

## 自作・非公式（2件）

|出典・問題名|時間（比較用 → 主解）|主な内容・検索語|主要解法|復習|
|---|---|---|---|---|
|[自作予想D　Santa Claus and Snow](../contests/predictions/2026-christmas/D.md)|O(N log N)|雪で移動距離が限られるサンタ。届けられる範囲内の子供の人数の和を最大化 ／ 予想D・クリスマス予想D・サンタ・雪・クリスマス・重み|二分探索・累積和|[一手・注意点](notes.md#note-prediction-d)|
|[自作予想C　Christmas Illumination](../contests/predictions/2026-christmas/C.md)|逐次反転 O(NQ) → いもす法 O(N+Q)|電球をまとめて反転。最長の連続点灯数 ／ 予想C・クリスマス予想C・反転・イルミネーション・クリスマス|いもす法|[一手・注意点](notes.md#note-prediction-c)|

<a id="examples"></a>

## 教材の小例（91件）

|出典・問題名|時間（比較用 → 主解）|主な内容・検索語|主要解法|復習|
|---|---|---|---|---|
|[小規模な二部グラフをDFSで解く](../algorithms/bipartite-matching.md#demo-bipartite-matching-matching)|O(V(E+1))|増加道で組み替える|二部マッチング|[一手・注意点](notes.md#note-demo-bipartite-matching-matching)|
|[Level 4：seenを新しい探索ごとに区別しないと、例の2組目を作れる？](../algorithms/bipartite-matching.md#drill-bipartite-matching-matching)|O(V(E+1))|増加道で組み替える|二部マッチング|[一手・注意点](notes.md#note-drill-bipartite-matching-matching)|
|[Level 5：基本DFSで1回ずつ増やす方法を、最大9万マスへそのまま使う？](../algorithms/bipartite-matching.md#drill-bipartite-matching-hopcroft)|O((V+E)√V)|層を使って複数の増加道を探す|Hopcroft–Karp法|[一手・注意点](notes.md#note-drill-bipartite-matching-hopcroft)|
|[二重ループの和を数える](../algorithms/complexity.md#demo-complexity-total)|O(N+M)|票のグループの長さを合計|二重ループの総和|[一手・注意点](notes.md#note-demo-complexity-total)|
|[帰りがけのイベントを明示する](../algorithms/dfs-bfs-advanced.md#demo-dfs-bfs-advanced-tree)|O(V+E)|子の終了後に部分木を集計|木のDFS|[一手・注意点](notes.md#note-demo-dfs-bfs-advanced-tree)|
|[再帰なしの3色DFS](../algorithms/dfs-bfs-advanced.md#demo-dfs-bfs-advanced-cycle)|O(V+E)|探索中へ戻る有向閉路を発見|3色DFS|[一手・注意点](notes.md#note-demo-dfs-bfs-advanced-cycle)|
|[経路の印を戻すDFS](../algorithms/dfs-bfs-advanced.md#demo-dfs-bfs-advanced-backtracking)|O(探索木の辺走査総数)|単純経路を全列挙し印を戻す|バックトラッキング|[一手・注意点](notes.md#note-demo-dfs-bfs-advanced-backtracking)|
|[全成分を2色に塗る](../algorithms/dfs-bfs-advanced.md#demo-dfs-bfs-advanced-bipartite)|O(V+E)|隣を反対の色で塗る|二部グラフ判定|[一手・注意点](notes.md#note-demo-dfs-bfs-advanced-bipartite)|
|[Level 2：頂点1の子に頂点5を追加すると、変わるsizeは？](../algorithms/dfs-bfs-advanced.md#drill-dfs-bfs-advanced-tree)|O(V+E)|子の終了後に部分木を集計|木のDFS|[一手・注意点](notes.md#note-drill-dfs-bfs-advanced-tree)|
|[Level 3：自己ループ1→1と、完了済みの頂点への辺は同じ扱い？](../algorithms/dfs-bfs-advanced.md#drill-dfs-bfs-advanced-cycle)|O(V+E)|探索中へ戻る有向閉路を発見|3色DFS|[一手・注意点](notes.md#note-drill-dfs-bfs-advanced-cycle)|
|[Level 3：この例でon_pathを最後にFalseへ戻さないと、どこで困る？](../algorithms/dfs-bfs-advanced.md#drill-dfs-bfs-advanced-backtracking)|O(探索木の辺走査総数)|単純経路を全列挙し印を戻す|バックトラッキング|[一手・注意点](notes.md#note-drill-dfs-bfs-advanced-backtracking)|
|[Level 4：二部グラフの星形K1,3で、全員を2人組にできる？](../algorithms/dfs-bfs-advanced.md#drill-dfs-bfs-advanced-bipartite)|O(V+E)|隣を反対の色で塗る|二部グラフ判定|[一手・注意点](notes.md#note-drill-dfs-bfs-advanced-bipartite)|
|[Level 3：ジャンプを1回だけ使える迷路なら、visitedは何を区別する？](../algorithms/dfs-bfs-modeling.md#drill-dfs-bfs-modeling-key-state)|鍵1個 O(HW)|同じ場所を鍵の有無で分ける|鍵付き状態BFS|[一手・注意点](notes.md#note-drill-dfs-bfs-modeling-key-state)|
|[例題A：街の道で、始点から目的地へ行けるか](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-reachability)|O(V+E)|始点から最後の頂点へ|到達可能性|[一手・注意点](notes.md#note-model-dfs-bfs-modeling-reachability)|
|[例題B：壁のある迷路で最短何回か](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-grid)|O(HW)|迷路で壁を避けて移動|グリッド探索|[一手・注意点](notes.md#note-model-dfs-bfs-modeling-grid)|
|[例題C：鍵を取ると扉を通れる迷路](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-key-state)|鍵1個 O(HW)|同じ場所を鍵の有無で分ける|鍵付き状態BFS|[一手・注意点](notes.md#note-model-dfs-bfs-modeling-key-state)|
|[例題D：隣り合う空きマスを、重ならずに組にする](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-matching)|O(V(E+1))|増加道で組み替える|二部マッチング|[一手・注意点](notes.md#note-model-dfs-bfs-modeling-matching)|
|[例題E：迷路でなくてもBFS — 距離D以内の人へ感染](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-virus)|O(N²)|感染者の近くの人を調べる|距離で辺を作る|[一手・注意点](notes.md#note-model-dfs-bfs-modeling-virus)|
|[始点0からV-1へ行けるか](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-reachability)|O(V+E)|始点から最後の頂点へ|到達可能性|[一手・注意点](notes.md#note-demo-dfs-bfs-patterns-reachability)|
|[全頂点を外側で確認する](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-components)|O(V+E)|未訪問から始める回数|連結成分|[一手・注意点](notes.md#note-demo-dfs-bfs-patterns-components)|
|[壁のある座標の到達判定](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-grid)|O(HW)|迷路で壁を避けて移動|グリッド探索|[一手・注意点](notes.md#note-demo-dfs-bfs-patterns-grid)|
|[最短経路を1つ復元する](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-path)|O(V+E)|初回発見時の親をたどる|経路復元|[一手・注意点](notes.md#note-demo-dfs-bfs-patterns-path)|
|[最寄りの始点からの距離](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-multi-source)|O(V+E)|最寄りの店や火元からの距離|複数始点BFS|[一手・注意点](notes.md#note-demo-dfs-bfs-patterns-multi-source)|
|[Level 1：V=1、E=0なら、0からV-1への答えは？](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-reachability)|O(V+E)|始点から最後の頂点へ|到達可能性|[一手・注意点](notes.md#note-drill-dfs-bfs-patterns-reachability)|
|[Level 2：全ての頂点が孤立していたら、成分数は？](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-components)|O(V+E)|未訪問から始める回数|連結成分|[一手・注意点](notes.md#note-drill-dfs-bfs-patterns-components)|
|[Level 3：この例で(1,1)も壁になった場合、Gへ行ける？](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-grid)|O(HW)|迷路で壁を避けて移動|グリッド探索|[一手・注意点](notes.md#note-drill-dfs-bfs-patterns-grid)|
|[Level 2：V=1の復元では経路と距離はどうなる？](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-path)|O(V+E)|初回発見時の親をたどる|経路復元|[一手・注意点](notes.md#note-drill-dfs-bfs-patterns-path)|
|[Level 3：始点が0と4ではなく1と3なら、距離一覧は？](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-multi-source)|O(V+E)|最寄りの店や火元からの距離|複数始点BFS|[一手・注意点](notes.md#note-drill-dfs-bfs-patterns-multi-source)|
|[鍵を取って同じ位置へ戻る](../algorithms/dfs-bfs-states.md#demo-dfs-bfs-states-key-state)|鍵1個 O(HW)|同じ場所を鍵の有無で分ける|鍵付き状態BFS|[一手・注意点](notes.md#note-demo-dfs-bfs-states-key-state)|
|[距離が改善されたら再登録する](../algorithms/dfs-bfs-states.md#demo-dfs-bfs-states-zero-one)|O(V+E)|無料移動を先に処理|0-1 BFS|[一手・注意点](notes.md#note-demo-dfs-bfs-states-zero-one)|
|[向きまで持つ0-1 BFS](../algorithms/dfs-bfs-states.md#demo-dfs-bfs-states-direction)|O(HW)|曲がる回数を最小にする|方向つき探索|[一手・注意点](notes.md#note-demo-dfs-bfs-states-direction)|
|[Level 3：distをH×Wへ戻すと、この入力で何を見落とす？](../algorithms/dfs-bfs-states.md#drill-dfs-bfs-states-key-state)|鍵1個 O(HW)|同じ場所を鍵の有無で分ける|鍵付き状態BFS|[一手・注意点](notes.md#note-drill-dfs-bfs-states-key-state)|
|[Level 4：同じ距離への遷移も全て再登録すると何が起きる？](../algorithms/dfs-bfs-states.md#drill-dfs-bfs-states-zero-one)|O(V+E)|無料移動を先に処理|0-1 BFS|[一手・注意点](notes.md#note-drill-dfs-bfs-states-zero-one)|
|[Level 4：1行のS..Gで方向変更回数は何回？歩数とは同じ？](../algorithms/dfs-bfs-states.md#drill-dfs-bfs-states-direction)|O(HW)|曲がる回数を最小にする|方向つき探索|[一手・注意点](notes.md#note-drill-dfs-bfs-states-direction)|
|[Level 3：鍵付きBFSに経路復元を追加すると、prevの次元と値は何にする？](../algorithms/dfs-bfs-transformations.md#drill-dfs-bfs-transformations-key-state)|鍵1個 O(HW)|同じ場所を鍵の有無で分ける|鍵付き状態BFS|[一手・注意点](notes.md#note-drill-dfs-bfs-transformations-key-state)|
|[フィボナッチ数列](../algorithms/dynamic-programming.md#demo-dynamic-programming-dp)|O(N)|隣り合う2項から次を作る|動的計画法・フィボナッチ|[一手・注意点](notes.md#note-demo-dynamic-programming-dp)|
|[依存順を求める](../algorithms/graph-patterns.md#demo-graph-patterns-kahn)|O(V+E)|入次数0から依存順に処理|トポロジカルソート|[一手・注意点](notes.md#note-demo-graph-patterns-kahn)|
|[全頂点対の距離](../algorithms/graph-patterns.md#demo-graph-patterns-floyd)|O(V³)|中継点を順に解禁する全点対距離|Warshall–Floyd|[一手・注意点](notes.md#note-demo-graph-patterns-floyd)|
|[1点代入と区間最小値](../algorithms/segment-tree.md#demo-segment-tree-segment)|O(N+Q log N)|1点変更と区間最小値|セグメント木|[一手・注意点](notes.md#note-demo-segment-tree-segment)|
|[複数条件をタプルにする](../algorithms/sorting.md#demo-sorting-sort)|O(N log N)|複数条件の順位をタプルで表す|ソート|[一手・注意点](notes.md#note-demo-sorting-sort)|
|[同じ文字の連続をまとめる](../algorithms/string-patterns.md#demo-string-patterns-rle)|O(N)|同じ文字の連続を数える|ランレングス圧縮|[一手・注意点](notes.md#note-demo-string-patterns-rle)|
|[パターンの全出現位置](../algorithms/string-patterns.md#demo-string-patterns-z)|O(N+M)|パターンの全出現位置|Z-algorithm|[一手・注意点](notes.md#note-demo-string-patterns-z)|
|[K回後の移動先](../algorithms/tree-and-doubling.md#demo-tree-and-doubling-doubling)|準備 O(N log(K+2))|K回後の移動先|ダブリング|[一手・注意点](notes.md#note-demo-tree-and-doubling-doubling)|
|[木の距離問い合わせ](../algorithms/tree-and-doubling.md#demo-tree-and-doubling-lca)|O((N+Q) log N)|木の距離を共通祖先で計算|最小共通祖先|[一手・注意点](notes.md#note-demo-tree-and-doubling-lca)|
|[標準DSUと連結成分数](../algorithms/union-find.md#demo-union-find-dsu)|O((N+M) α(N))|根を結合し成分を数える|Union-Find|[一手・注意点](notes.md#note-demo-union-find-dsu)|
|[昇順・降順・安定な複数キー](../learning-notes/01_sorting.md#demo-01-sorting-sort)|O(N log N)|複数条件の順位をタプルで表す|ソート|[一手・注意点](notes.md#note-demo-01-sorting-sort)|
|[マージソート](../learning-notes/01_sorting.md#demo-01-sorting-merge-sort)|O(N log N)|半分ずつ整列し併合|マージソート|[一手・注意点](notes.md#note-demo-01-sorting-merge-sort)|
|[座標圧縮](../learning-notes/01_sorting.md#demo-01-sorting-compression)|O(N log N)|巨大な座標を順位へ変換|座標圧縮|[一手・注意点](notes.md#note-demo-01-sorting-compression)|
|[bisectで範囲と個数を調べる](../learning-notes/02_binary_search.md#demo-02-binary-search-binary)|O(N log N)（整列込み）|昇順配列の境界4パターン|二分探索|[一手・注意点](notes.md#note-demo-02-binary-search-binary)|
|[答えを二分探索する](../learning-notes/02_binary_search.md#demo-02-binary-search-answer-search)|O(log U) 回の判定|最大の可否を判定する|答えの二分探索|[一手・注意点](notes.md#note-demo-02-binary-search-answer-search)|
|[ソート＋二分探索：最も近い値](../learning-notes/02_binary_search.md#demo-02-binary-search-nearest)|O(N log N+Q log N)|挿入位置の前と後を比べる|最も近い値|[一手・注意点](notes.md#note-demo-02-binary-search-nearest)|
|[累積和＋二分探索：予算内の最大個数](../learning-notes/02_binary_search.md#demo-02-binary-search-budget)|O(N+Q log N)|累積和に対して境界を探す|予算内の最大個数|[一手・注意点](notes.md#note-demo-02-binary-search-budget)|
|[階段の登り方](../learning-notes/03_dp.md#demo-03-dp-stairs)|O(N)|最後の一歩で分けて経路を数える|階段DP|[一手・注意点](notes.md#note-demo-03-dp-stairs)|
|[0/1ナップサック](../learning-notes/03_dp.md#demo-03-dp-dp-bag)|O(NW)|最大価値、個数制限による更新方向|ナップサックDP|[一手・注意点](notes.md#note-demo-03-dp-dp-bag)|
|[区間の最小併合費用](../learning-notes/03_dp.md#demo-03-dp-dp-interval)|O(N³)|短い区間から併合費用を求める|区間DP|[一手・注意点](notes.md#note-demo-03-dp-dp-interval)|
|[LISの長さ](../learning-notes/03_dp.md#demo-03-dp-lis)|O(N log N)|長さごとの末尾最小値|最長増加部分列|[一手・注意点](notes.md#note-demo-03-dp-lis)|
|[終了時刻順の区間選択](../learning-notes/04_greedy.md#demo-04-greedy-greedy)|O(N log N)|半開区間なら接してよい。閉区間の仕事と比較|区間貪欲・交換法|[一手・注意点](notes.md#note-demo-04-greedy-greedy)|
|[BFSの距離と、スタックDFSの到達数](../learning-notes/05_graph.md#demo-05-graph-bfs)|O(V+E)|キューとスタックを手で追う|BFS・DFSの基本|[一手・注意点](notes.md#note-demo-05-graph-bfs)|
|[再帰DFSの呼び出しと復帰](../learning-notes/05_graph.md#demo-05-graph-dfs)|O(V+E)|行きと帰りの順番を追う|再帰DFS|[一手・注意点](notes.md#note-demo-05-graph-dfs)|
|[再帰と同じ順序の反復DFS](../learning-notes/05_graph.md#demo-05-graph-stack)|O(V+E)|再帰と同じ順序を再現|反復DFS|[一手・注意点](notes.md#note-demo-05-graph-stack)|
|[非負重みの最短距離](../learning-notes/05_graph.md#demo-05-graph-dijkstra)|O((V+E) log V)|非負重みの単純グラフで最短距離|Dijkstra法|[一手・注意点](notes.md#note-demo-05-graph-dijkstra)|
|[Level 1：基礎例のBFSで、0の隣接先を3,1の順に変えると距離は変わる？](../learning-notes/05_graph.md#drill-05-graph-bfs)|O(V+E)|キューとスタックを手で追う|BFS・DFSの基本|[一手・注意点](notes.md#note-drill-05-graph-bfs)|
|[Level 2：再帰DFSのenterとexitを手で列挙する。なぜexit 0が最後？](../learning-notes/05_graph.md#drill-05-graph-dfs)|O(V+E)|行きと帰りの順番を追う|再帰DFS|[一手・注意点](notes.md#note-drill-05-graph-dfs)|
|[Level 3：距離だけでなく実際の経路が欲しくなったら、何を1つ追加する？](../learning-notes/05_graph.md#drill-05-graph-path)|O(V+E)|初回発見時の親をたどる|経路復元|[一手・注意点](notes.md#note-drill-05-graph-path)|
|[頻度集計と上位の値](../learning-notes/06_data_structures.md#demo-06-data-structures-structures)|平均 O(N)|繰り返す操作から選ぶ|データ構造|[一手・注意点](notes.md#note-demo-06-data-structures-structures)|
|[Union-Findによる連結判定](../learning-notes/06_data_structures.md#demo-06-data-structures-dsu)|O(N+Q α(N))|根を結合し成分を数える|Union-Find|[一手・注意点](notes.md#note-demo-06-data-structures-dsu)|
|[1点加算と区間和](../learning-notes/06_data_structures.md#demo-06-data-structures-fenwick)|O(N+Q log N)|1点加算と区間和|Fenwick木|[一手・注意点](notes.md#note-demo-06-data-structures-fenwick)|
|[GCD・LCM・素因数分解](../learning-notes/07_math.md#demo-07-math-math)|O(√a+log min(a,b))|素因数・合同式・組合せ|整数数学|[一手・注意点](notes.md#note-demo-07-math-math)|
|[篩と組合せの前計算](../learning-notes/07_math.md#demo-07-math-sieve)|O(N log log(N+2)+log p)|篩と合同式を前計算|素数表と組合せ|[一手・注意点](notes.md#note-demo-07-math-sieve)|
|[部分集合和のbit全探索](../learning-notes/08_bit.md#demo-08-bit-bit)|O(N·2^N)|部分集合と部分集合和|bit全探索|[一手・注意点](notes.md#note-demo-08-bit-bit)|
|[指定した集合の全部分集合](../learning-notes/08_bit.md#demo-08-bit-submask)|O(2^K) 回の更新|立ったKビットからさらに選ぶ|部分集合の列挙|[一手・注意点](notes.md#note-demo-08-bit-submask)|
|[累積和の区間問い合わせ](../learning-notes/09_complexity.md#demo-09-complexity-prefix)|O(N+Q)|左端までの合計を引く|累積和|[一手・注意点](notes.md#note-demo-09-complexity-prefix)|
|[非負数列の最長区間](../learning-notes/09_complexity.md#demo-09-complexity-window)|O(N)|負数で和の単調性が崩れる|連続区間の条件|[一手・注意点](notes.md#note-demo-09-complexity-window)|
|[Level 1：0–1–2と0–3のグラフを始点0から探索する。BFSのキューとDFSのスタックを各操作後に書く。](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-bfs)|O(V+E)|キューとスタックを手で追う|BFS・DFSの基本|[一手・注意点](notes.md#note-drill-graph-search-roadmap-bfs)|
|[Level 2：盤面「..# / #.# / #..」の空きマスのグループ数を求める。](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-grid)|O(HW)|迷路で壁を避けて移動|グリッド探索|[一手・注意点](notes.md#note-drill-graph-search-roadmap-grid)|
|[Level 3：盤面a.SAGで、SからGへの最短歩数を求める。鍵aを取るまで扉Aを通れない。](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-key-state)|鍵1個 O(HW)|同じ場所を鍵の有無で分ける|鍵付き状態BFS|[一手・注意点](notes.md#note-drill-graph-search-roadmap-key-state)|
|[Level 4：左0は右0,1を選べる。左1は右0だけを選べる。左0→右0を先に決めた後で最大何組にできる？](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-matching)|O(V(E+1))|増加道で組み替える|二部マッチング|[一手・注意点](notes.md#note-drill-graph-search-roadmap-matching)|
|[Level 5：同じ迷路で、(a)歩数最小、(b)曲がる回数最小、(c)隣接空きマスの重複なしペア数最大を別々に求める。どの状態・手法を選ぶ？](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-direction)|歩数・方向 O(HW)、割当 O(HW√(HW))|曲がる回数を最小にする|方向つき探索|[一手・注意点](notes.md#note-drill-graph-search-roadmap-direction)|
|[圧縮・復元・圧縮後の頻度](../techniques/coordinate-compression.md#demo-coordinate-compression-compression)|O(N log N)|巨大な座標を順位へ変換|座標圧縮|[一手・注意点](notes.md#note-demo-coordinate-compression-compression)|
|[同じ値を選ぶ2要素の組数](../techniques/hash-maps-and-sets.md#demo-hash-maps-and-sets-hash)|平均 O(N)|同じ値を選ぶ2要素の組数|連想配列と集合|[一手・注意点](notes.md#note-demo-hash-maps-and-sets-hash)|
|[区間内の指定値の個数](../techniques/hash-maps-and-sets.md#demo-hash-maps-and-sets-positions)|平均 O(N+Q log N)|区間内の指定値の個数|出現位置の逆引き|[一手・注意点](notes.md#note-demo-hash-maps-and-sets-positions)|
|[和集合の区間と長さ](../techniques/interval-merging.md#demo-interval-merging-merging)|O(N log N)|予約の和集合と被覆長|区間マージ|[一手・注意点](notes.md#note-demo-interval-merging-merging)|
|[独立ケースの更新と復元の例](../techniques/partial-updates.md#demo-partial-updates-partial)|O(N+K)|票の変更先だけを比較する|差分更新と復元|[一手・注意点](notes.md#note-demo-partial-updates-partial)|
|[1次元累積和：区間和を引き算にする](../techniques/prefix-sums-and-imos.md#demo-prefix-sums-and-imos-prefix)|O(N+Q)|左端までの合計を引く|累積和|[一手・注意点](notes.md#note-demo-prefix-sums-and-imos-prefix)|
|[区間加算の一括処理](../techniques/prefix-sums-and-imos.md#demo-prefix-sums-and-imos-imos)|O(N+Q)|区間加算を両端の更新へ|いもす法|[一手・注意点](notes.md#note-demo-prefix-sums-and-imos-imos)|
|[長方形の和](../techniques/prefix-sums-and-imos.md#demo-prefix-sums-and-imos-rectangle)|O(HW+Q)|長方形を4隅で計算|2次元累積和|[一手・注意点](notes.md#note-demo-prefix-sums-and-imos-rectangle)|
|[重複しない最長連続区間](../techniques/sliding-window-and-counting.md#demo-sliding-window-and-counting-sliding)|平均 O(N)|重複しない最長の連続区間|しゃくとり法|[一手・注意点](notes.md#note-demo-sliding-window-and-counting-sliding)|
|[和がKの非空連続区間数](../techniques/sliding-window-and-counting.md#demo-sliding-window-and-counting-sum-k)|平均 O(N)|負数があっても過去の累積和を探せる|和がKの連続区間数|[一手・注意点](notes.md#note-demo-sliding-window-and-counting-sum-k)|
|[目標Pを部分列として選ぶ方法数](../techniques/subsequence-counting.md#demo-subsequence-counting-subsequence)|O(NM)|目標M文字を後ろから更新|部分列の数え上げ|[一手・注意点](notes.md#note-demo-subsequence-counting-subsequence)|
|[実行可能な境界テスト](../techniques/tie-breaking.md#demo-tie-breaking-tie)|O(N log N)|同票なら小さい番号を優先|同点処理|[一手・注意点](notes.md#note-demo-tie-breaking-tie)|
|[1回の走査で求める](../techniques/top-two-values.md#demo-top-two-values-top-two)|O(N)|最大を除くときの次点を持つ|上位2要素|[一手・注意点](notes.md#note-demo-top-two-values-top-two)|
