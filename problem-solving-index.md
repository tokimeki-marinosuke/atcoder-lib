# 困りごとから探す索引

[過去問](catalog/problems.md) · [Python操作表](catalog/python.md) · [解法と計算量](catalog/methods.md) · [振り返り](catalog/reviews.md)

N は要素・人、Q は質問、M は辺・票・もう一方の列の長さ、V/E は頂点数/辺数、H/W は縦横、X は目標値。表は代表的な解法の時間です。

## 例を手で解いたら、最初に何を書けばいい？

|問題の言葉|最初に書くことと時間|一語が変わったら|
|---|---|---|
|[何個？](learning-notes/basics.md#count)・[一番大きい？](learning-notes/basics.md#maximum)|1周して数える、最大を取る O(N)|以下の個数なら [bisect](python/bisect.md#py-bisect-right) 各 O(log N)、合計なら累積和も使う|
|[2人の和がX](learning-notes/basics.md#pairs)・[種類ごとの数](learning-notes/basics.md#frequency)|異なる添字を全列挙 O(N²)|既出分を [辞書に追加](python/dict.md#py-dict) して平均 O(N)|
|[区間の合計](learning-notes/basics.md#sum)・[加算](learning-notes/basics.md#add)|対象範囲を直接回す O(NQ)|質問だけ・最後だけなら累積や差分で O(N+Q)|
|[連続区間](learning-notes/basics.md#window)・[予約の重なり](learning-notes/basics.md#interval)|両端の全列挙 O(N²)、予約2件なら比較 O(1)|片側を動かすと条件は一方向に変わるか|
|[移動後](learning-notes/basics.md#move)・[着けるか](learning-notes/basics.md#walk)|K回進む O(K)、隣を列挙 O(V+E)|同じ場所で選択肢が変わるなら状態を足す|
|[選ぶ・選ばない](learning-notes/basics.md#choices)・[最大いくつ](learning-notes/basics.md#answer)|全列挙 O(N·2^N) または上限Uまで O(U) 回判定|同じ続きなら [DP](learning-notes/dp-practice.md#jump)、可否が単調なら二分探索|
|1行の書き方や戻り値を忘れた|[入力と添字](python/input.md)・[listと文字列](python/lists.md)・[数と集計](python/numbers.md)|[辞書・集合](python/dict.md)・[並べ替え](python/bisect.md)・[標準ライブラリ](python/tools.md) の時間と実行結果を照合|
|本番で止まった場所からやり直したい|[大会と各問の記録](catalog/reviews.md)で次の一手を確認|[ABC489の記録](contests/ABC489.md)・[解答を隠す練習と次回の記入欄](learning-notes/retry.md)|

**技術名が分からないときは、問題を読んで困っている言葉から探してください。** 各行の「最初に試すこと」を手元の例で試し、詳しく知りたくなったら右の資料へ進みます。リンク先には、独立した技術ページだけでなく、問題の解説内の章も含みます。

- [1個動かす・AをBにする・両端は合う](#operation-and-comparison)
- [同じ結果を数えてしまう・何を1回と数えるか](#counting-and-duplicates)
- [区間・範囲・まとめて更新](#ranges-and-updates)
- [値や境界を探す・候補を選ぶ](#search-and-choice)
- [移動・つながり・依存関係・最適値](#graphs-and-states)
- [間に合わない・正しいか分からない](#complexity-and-correctness)

技術名が既に分かるときは[頻出技術の早見表](algorithms/common-techniques.md)、順に学ぶときは[茶色→緑色の学習順](learning-notes/brown-to-green.md)へ進めます。

<a id="operation-and-comparison"></a>

## 1. 1個動かす・AをBにする・両端は合う

検索語：カード、取り出して挿入、並べ替え、巡回シフト、ずれる、不一致、真ん中、不変量。

|困りごと・問題文の言葉|最初に試すこと → 考え方の名前|読む資料・場所|時間の目安|
|---|---|---|---|
|1個取り出して別の位置に入れると、どこが変わる？|短い配列を手で動かし、動く区間とずれる方向を書く → 操作の言い換え|[C：Move One Card](contests/C-Move-One-Card.md) の2・5・6章|O(N)|
|配列Aを配列Bにできるか調べたい|最初と最後の不一致を囲む → 不一致区間への絞り込み|[C：Move One Card](contests/C-Move-One-Card.md) の2・5章（fir / fin）|O(N)|
|両端は合うのに、判定が間違う・中央を見落とす|区間の中身も1つずつずれるか比較する → 区間全体の検証|[C：Move One Card](contests/C-Move-One-Card.md) の3・5章（反例とall）|O(N)|
|操作しても、絶対に変えられないものはある？|値ごとの個数などを確認する → 不変量。移動だけでは個数は変わらないが、個数一致だけで十分とは限らない|[C：Move One Card](contests/C-Move-One-Card.md) の1・5章|O(N)|

<a id="counting-and-duplicates"></a>

## 2. 同じ結果を数えてしまう・何を1回と数えるか

検索語：重複、異なる配列、種類数、操作数、結果の数、代表、正規化、一対一対応、連続する同じ値。

|困りごと・問題文の言葉|最初に試すこと → 考え方の名前|読む資料・場所|時間の目安|
|---|---|---|---|
|異なる操作なのに、同じ結果ができてしまう|同じ結果を並べ、1つだけ残す規則を探す → 正規化・代表の選択|[左移動の種類数（今回のDで使う考え方）](techniques/count-distinct-left-moves.md) の4・9章|O(N)|
|操作数を数えたのに、答えの種類数と合わない|「結果1つにつき、代表がちょうど1つ」を説明する → 一対一対応|[左移動の種類数](techniques/count-distinct-left-moves.md) の1・9章|O(N)|
|同じ数字が続くと、どの位置を数えればいい？|連続するかたまりの左端を代表にする。離れた同じ値は別に考える → 連続同値の代表化|[左移動の種類数](techniques/count-distinct-left-moves.md) の5章|O(N)|
|同じ値の個数を引くと、なぜ結果の数になる？|まず重複しない代表を決め、その数を頻度で計算する → 頻度管理による数え上げ|[左移動の種類数](techniques/count-distinct-left-moves.md) の3・4・9章（cnt / ans）|O(N)|
|同じ値が何回あるか、何組できるか知りたい|値ごとの出現数を持つ → Counter・頻度表|[連想配列・集合](techniques/hash-maps-and-sets.md) の「同じ値を選ぶ2要素の組数」|平均 O(N)|

<a id="ranges-and-updates"></a>

## 3. 区間・範囲・まとめて更新

検索語：連続区間、部分配列、区間和、長方形、更新、重なり、巨大座標。

|困りごと・問題文の言葉|最初に試すこと → 考え方の名前|読む資料|時間の目安|
|---|---|---|---|
|同じ配列の区間和を何度も足し直している|左からの合計を作り、右−左で答える → 累積和|[累積和・いもす法](techniques/prefix-sums-and-imos.md)|O(N+Q)|
|範囲内の全要素へ、何度も加算・点灯反転している|更新を終えてから読むなら両端だけ記録する。反転は回数の偶奇で判定する → いもす法|[累積和・いもす法](techniques/prefix-sums-and-imos.md)・[自作予想C — Christmas Illumination](contests/predictions/2026-christmas/C.md)|O(N+Q)|
|全マスを同時に更新したい・新しい値をすぐ使ってよいか迷う|更新前後を分ける。確定時刻が層になるなら、自分より前の層だけ使う → 二重バッファ・多始点BFS|[B178のシミュレーションとBFS](contests/paiza-B178.md)|多始点 O(NM)|
|条件を満たす最長の連続区間が欲しい|右端を伸ばし、違反が消えるまで左端を進められるか考える → しゃくとり法|[しゃくとり・区間集計](techniques/sliding-window-and-counting.md)|平均 O(N)|
|負数も含む配列で、和がKの区間を数えたい|過去の累積和の出現回数を持つ → 累積和＋辞書|[しゃくとり・区間集計](techniques/sliding-window-and-counting.md)|平均 O(N)|
|会議中ずっと空いている部屋は何室？|前に終了・後に開始の2条件に分ける → 半開区間と二分探索|[ABC489 C](contests/ABC489-C.md)|O((N+Q) log N)|
|重なった時間・範囲の総長が欲しい|開始位置順に見て重なるものを併合する → 区間マージ|[区間マージ](techniques/interval-merging.md)|O(N log N)|
|座標や値が大きすぎて配列を作れない|大小関係だけで足りるか確認し、小さい順位へ変換する → 座標圧縮。距離は元の値で扱う|[座標圧縮](techniques/coordinate-compression.md)・[ABC213 Cの行列圧縮](contests/ABC213-C.md)|O(N log N)|
|配列の変更と区間集計が交互に来る|必要な演算を確認する → 区間和ならFenwick木、最小値などならセグメント木|[データ構造](learning-notes/06_data_structures.md)・[セグメント木](algorithms/segment-tree.md)|各 O(log N)|

<a id="search-and-choice"></a>

## 4. 値や境界を探す・候補を選ぶ

検索語：存在、出現位置、順位、何個まで、最小、最大、除外、同点。

|困りごと・問題文の言葉|最初に試すこと → 考え方の名前|読む資料|時間の目安|
|---|---|---|---|
|毎回、配列の中を探している|存在だけか、個数や位置も必要かを分ける → set・dict・逆引き|[連想配列・集合](techniques/hash-maps-and-sets.md)・[値から現在の添字を逆引き](techniques/inverse-positions.md#current-positions)|所属・辞書参照 平均 O(1)|
|数列を並べ替えたい・別の配列にしたい。交換操作や最小回数も必要|任意の2位置を交換できるか、値に重複がないか確認する → 逆引き・巡回置換|[交換テンプレートと選択表](techniques/swap-sorting.md)・[ABC350 C](contests/ABC350-C.md)|順列 O(N)・ソート込み 平均 O(N log N)|
|ある値以上・以下、予算内で何個までか知りたい|順序や判定が単調かを確認する → ソート・二分探索・累積和との組み合わせ|[ソート](algorithms/sorting.md)・[二分探索](learning-notes/02_binary_search.md)・[ABC231 Cの個数取得](contests/ABC231-C.md)・[ABC487 Eの個数からK番目を探す二分探索](contests/ABC487-E.md#kth-value)|整列後 各 O(log N)|
|移動距離に上限があり、通過した家の得点を最大にしたい|最初に訪れる端を固定し、残り距離と原点から訪問範囲を求める → 二分探索・累積和|[自作予想D — Santa Claus and Snow](contests/predictions/2026-christmas/D.md)|O(N log N)|
|1位を除外した後の最大値を毎回探している|元の1位と2位を保持する → 上位2要素|[最大値と2番目の最大値](techniques/top-two-values.md)|準備 O(N)・各 O(1)|
|一部の候補だけ変わるのに全員を再計算している|基準状態を持ち、変更先だけ見る条件を確認する → 差分更新・復元|[差分更新](techniques/partial-updates.md)・[ABC483 C](contests/ABC483-C.md)|O(N+M)|
|同点のときに答えが変わる|優先条件を順番に並べる → タプル比較・同点処理|[同点処理](techniques/tie-breaking.md)|2数比較 O(1)|
|最小値・最大値を取り出し続けたい|先頭だけを素早く管理する → ヒープ|[データ構造](learning-notes/06_data_structures.md)|各 O(log N)|

<a id="graphs-and-states"></a>

## 5. 移動・つながり・依存関係・最適値

|困りごと・問題文の言葉|最初に試すこと → 考え方の名前|読む資料|時間の目安|
|---|---|---|---|
|グリッドで移動できるか調べたい|座標を頂点にし、壁ではない4近傍をその場で生成する → グリッド探索|[グラフへの変換](algorithms/dfs-bfs-modeling.md)・[グリッドの実装](algorithms/dfs-bfs-patterns.md#grid)|O(HW)|
|最短何回で到達できる？ 実際の道順も欲しい|全移動が1ならBFS。初回発見時の親を記録する → 最短距離・経路復元|[基礎の追跡](learning-notes/05_graph.md)・[経路復元](algorithms/dfs-bfs-patterns.md#path)|O(V+E)|
|全部のグループ・島を数えたい|未訪問の頂点から探索を始めた回数を数える → 連結成分|[連結成分](algorithms/dfs-bfs-patterns.md#components)|O(V+E)|
|複数の火元や店から最も近い距離を知りたい|全始点を同時に距離0にする → 複数始点BFS|[複数始点BFS](algorithms/dfs-bfs-patterns.md#multi-source)・[温度分布の確定時刻](contests/paiza-B178.md)|O(V+E)|
|位置以外に鍵・向き・残り回数も管理したい|同じ位置でも未来の行動が違えば別頂点 → 状態BFS|[状態の設計](algorithms/dfs-bfs-modeling.md)・[鍵付きの実装](algorithms/dfs-bfs-states.md#key-state)・[ABC487 Cで座標から偶奇が決まる理由](contests/ABC487-C.md#parity)|鍵1個 O(HW)|
|無料の移動と有料の移動、方向変更だけを最小化したい|コストが0/1なら先頭と末尾を使い分ける → 0-1 BFS|[0-1 BFS](algorithms/dfs-bfs-states.md#zero-one)・[位置＋方向](algorithms/dfs-bfs-states.md#direction-state)|O(V+E)|
|道ごとに移動コストが違う|非負重みか確認し、暫定距離の小さい順に処理する → Dijkstra|[グラフ探索](learning-notes/05_graph.md)|O((V+E) log V)|
|辺の入力はないが、距離などの条件を満たす相手へ広がる|その場で全候補を調べ、未訪問の隣接先を登録する → 条件で辺を生成するBFS|[ABC304 C — Virus](contests/ABC304-C.md)|O(N²)|
|道を追加しながら、同じグループか調べたい|連結成分をまとめる → Union-Find|[標準DSU](algorithms/union-find.md)・[ABC284 Cの成分数](contests/ABC284-C.md)|各償却 O(α(N))|
|辺の削除後の連結性を何度も調べたい|全クエリが分かるなら逆順で追加へ変える。追加削除が混在するならRollbackなどを検討|[Union-Findの削除・逆順・Rollback](algorithms/union-find.md)|逆順 O(N+M α(N))|
|前提作業があり、処理順が分からない|前提が残っていない作業から処理する → トポロジカルソート|[グラフの典型](algorithms/graph-patterns.md)|O(V+E)|
|プレゼントを誰も希望しないときは？|希望者0を1人外して行き先だけ更新する → 関数グラフ|[ABC489 D](contests/ABC489-D.md)・[前提を外す処理](algorithms/graph-patterns.md#kahn)|O(N)|
|処理が循環していないか調べたい|未訪問・探索中・完了を分ける → 有向閉路検出|[3色DFS](algorithms/dfs-bfs-advanced.md#cycle)|O(V+E)|
|子孫を全部数えたい・子の結果から親を計算したい|子の終了後に集計する → 帰りがけと部分木|[木のDFS](algorithms/dfs-bfs-advanced.md#tree)|O(N)|
|同じ場所を使わない全ての経路を試したい|現在の経路だけに印を付け、戻るときに取り消す → バックトラッキング|[全探索のDFS](algorithms/dfs-bfs-advanced.md#backtracking)|最悪 O(V·V!)|
|隣り合うものを違う2グループへ分けたい|辺の両端を反対色にする → 二部判定|[二部グラフ判定](algorithms/dfs-bfs-advanced.md#bipartite)|O(V+E)|
|すでに決めた組み合わせを変更して割当数を増やしたい|空いている相手まで交互にたどり、ペアを反転する → 増加道・最大マッチング|[基本DFSマッチング](algorithms/bipartite-matching.md#basic-matching)|O(V(E+1))|
|空きマスを2マスずつ、なるべく多く埋めたい|市松模様で二部グラフへ。マスを重複使用しない辺を選ぶ → 最大マッチング|[paiza S082](contests/paiza-S082.md)・[高速法](algorithms/bipartite-matching.md#hopcroft-karp)|O(HW√(HW))|
|同じ部分問題を何度も解いている|状態・初期値・遷移を決めて答えを再利用する → DP|[DPの入口](algorithms/dynamic-programming.md)・[DP詳説](learning-notes/03_dp.md)・[通り数・費用・復元の練習](learning-notes/dp-practice.md#ways)・[価値合計でDP](learning-notes/dp-practice.md#value)|階段 O(N)・価値 O(NV)|
|1回の操作のはずが、同じターンに状態を何度も使ってしまう|段階iと位置jを定義し、読み取り前状態と書き込み先を分ける → 到達可能性DP|[ABC240 Cの2配列・set DP](contests/ABC240-C.md)|O(NX)|
|文字を飛び飛びに選ぶ方法を全て試すと重複計算が多い|途中まで目標を作る方法数を保存する → 部分列カウントDP|[B185の全探索からDPへ](contests/paiza-B185.md)・[任意の目標Pと逆順更新](techniques/subsequence-counting.md)|目標長 M で O(NM)|
|よさそうなものから選んでいいか分からない|その選択へ交換しても損しないか説明する → 貪欲法・交換法|[半開区間の貪欲法](learning-notes/04_greedy.md)・[paizaの閉区間の仕事](contests/paiza-scheduling.md) O(N log N)|O(N log N)|
|同じ移動を大量に繰り返す・木の2点距離が欲しい|2のべき乗回の移動を前計算する → ダブリング・LCA|[木とダブリング](algorithms/tree-and-doubling.md)・[ABC488 D 部屋の一斉移動](contests/ABC488-D.md) O(N log N)|K歩の準備 O(N log(K+2))|
|文字の連続やパターンの出現を調べたい|連続区間の集約か、一致位置の探索かを分ける → ランレングス・Z-algorithm|[文字列処理](algorithms/string-patterns.md)|O(N+M)|
|約数・倍数・素数・大きな数の余りを扱う|整数の性質で調べる数を減らす → GCD・篩・剰余|[数学](learning-notes/07_math.md)・[ABC487 Eの余りの周期](contests/ABC487-E.md#remainder-period)|試し割り O(√N)|

<a id="complexity-and-correctness"></a>

## 6. 間に合わない・正しいか分からない

|困りごと|最初に試すこと → 考え方の名前|読む資料・場所|時間の目安|
|---|---|---|---|
|二重ループなので無理だと思ったが、各要素は数回しか見ていない|内側の長さの総和を数える → 計算量の合計評価|[計算量](algorithms/complexity.md)・[ABC483 C](contests/ABC483-C.md)|O(N+M)|
|本当にこの候補だけ調べて十分？|省いた候補が勝てない理由・区間を縮められる理由を説明する → 正しさの証明|[差分更新](techniques/partial-updates.md)・[C：Move One Card](contests/C-Move-One-Card.md) の6章|移動 O(N)・選挙 O(N+M)|
|実装は動いたが、自信がない|小入力で全操作を試し、速い解法と照合する → 愚直解による検証|[WA・TLE・REの最小反例](learning-notes/debug.md)・[C：Move One Card](contests/C-Move-One-Card.md) の8章・[左移動の種類数](techniques/count-distinct-left-moves.md) の7章・[ABC487 Bのローカル検証](contests/ABC487-B.md#stress-test)|左移動を列挙 O(N³)|
|最初から条件を満たしているのに1回多く動く|ループ先頭で変数の意味を決め、初期状態のまま終了条件を試す → ループ不変条件|[ABC487 Bの終了判定と更新順](contests/ABC487-B.md#loop-invariant)|ABC487 B は O(1)|
|全パターンを試してよい制約か分からない|候補数と1候補の処理量を掛ける → 全探索・bit全探索の見積もり|[制約計算と空間](learning-notes/cost.md)・[計算量](learning-notes/09_complexity.md)・[bit全探索](learning-notes/08_bit.md)|bit列挙 O(N·2^N)|

## 今後の教材を追加するとき

1. 「何という技術か」より先に、**どんな言葉で困っていたか**を1つ以上選びます。
2. 既存の行に当てはまる場合は、その行の資料欄に対応する教材・読む章を追記します。行がない場合だけ、適切な分類に追加します。
3. 新しい教材からこの索引へ戻れるリンクも付けます。既存教材の移動・改名や一斉改稿は不要です。
4. 技術の名前だけ並べず、「最初に試すこと」と成立条件を短く添えます。詳細解説はリンク先に置き、ここには重複して書きません。
5. リンク先が実在し、案内する考え方がそのページに書かれていることを確認します。独立ページがない考え方は、今回のように問題教材の該当章へ案内します。

[目録への登録と再生成](README.md) · [問題別の一手](catalog/notes.md) · [旧教材との対応](catalog/migration.md)
