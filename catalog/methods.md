# 解法名から探す

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

N は要素・人数、Q は質問数、K は種類・選択数、X は目標値、U は値域上限。H×W は盤面、V と E は頂点・辺、M はもう一方の列や辺・票の数。個別の定義は各問題を参照。

[制約別の時間と空間](../learning-notes/cost.md) · [問題文から選ぶ](../learning-notes/basics.md)

## 基本の解法

|名前|時間|主な内容|練習・関連|
|---|---|---|---|
|[制約と計算量の一覧](../learning-notes/cost.md)|走査 O(NQ)・準備後 O(Q log N)|20万の積と前処理、空間を比較|[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）|
|[WA・TLE・REを直す](../learning-notes/debug.md)|走査 O(N)・二重 O(N²)|添字・初期化・反例・総回数|[制約と計算量の一覧](../learning-notes/cost.md)（走査 O(NQ)・準備後 O(Q log N)・20万の積と前処理、空間を比較）|
|[条件を満たす数](../learning-notes/basics.md#count)|O(N)|何個か聞かれたら1回走査|[`sum(a, start=0)`](../python/numbers.md#py-sum)（O(N)・合計や真の個数を得る）|
|[一番大きい値](../learning-notes/basics.md#maximum)|O(N)|全体の最大から上位K個へ|[`max(a)`](../python/numbers.md#py-max)（O(N)・一番大きい値を探す）|
|[2人を選ぶ](../learning-notes/basics.md#pairs)|O(N²) → 平均 O(N)|和がXの異なる添字を過去の頻度で数える|[`dict.get(key, default)`](../python/dict.md#py-get)（平均 O(1)・キーがないときだけ既定値を返す）|
|[種類ごとの数](../learning-notes/basics.md#frequency)|平均 O(N)|同じ入力で配列・辞書・Counterを比較|[`Counter(a)`](../python/tools.md#py-counter)（構築 平均 O(N)・参照 平均 O(1)・値の頻度を一度に数える）|
|[区間の合計](../learning-notes/basics.md#sum)|O(NQ) → O(N+Q)|同じ値を何回足し直すか|[累積和](../techniques/prefix-sums-and-imos.md#prefix)（O(N+Q)・左端までの合計を引く）|
|[区間に加算](../learning-notes/basics.md#add)|O(NQ) → O(N+Q)|最後にだけ読むなら差分に記録|[いもす法](../techniques/prefix-sums-and-imos.md#imos)（O(N+Q)・区間加算を両端の更新へ）|
|[連続区間の条件](../learning-notes/basics.md#window)|O(N²) → O(N)|負数で和の単調性が崩れる|[しゃくとり法](../techniques/sliding-window-and-counting.md)（平均 O(N)・重複しない最長の連続区間）|
|[予約の重なり](../learning-notes/basics.md#interval)|比較 O(1)・整列 O(N log N)|会議の端点、空き部屋・仕事選択と和集合の違い|[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）|
|[関数グラフ](../learning-notes/basics.md#move)|1人 O(K)・閉路抽出 O(N)|部屋の一斉移動と交換、合流と閉路の違い|[ABC488 D　Moving Rooms](../contests/ABC488-D.md)（全員のリストを移す O(N²) → 関数グラフ・ダブリング O(N log N)・いつか同じ場所に集まる組数）|
|[たどり着けるか](../learning-notes/basics.md#walk)|O(V+E)|隣を列挙し訪問管理|[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う）|
|[選ぶ・選ばない](../learning-notes/basics.md#choices)|O(N·2^N) → O(NX)|選択を列挙し同じ続きをまとめる|[二択から作るDP](../learning-notes/dp-practice.md#jump)（O(NX)・ジャンプでちょうどX。次の配列へ更新する）|
|[答えの二分探索](../learning-notes/basics.md#answer)|O(log U) 回の判定|最大の可否を判定する|[ABC146 C　Buy an Integer](notes.md#abc146-c)（O(log U) 回の判定・予算以内の最大整数）|
|[二択から作るDP](../learning-notes/dp-practice.md#jump)|O(NX)|ジャンプでちょうどX。次の配列へ更新する|[ABC240 C　Jumping Takahashi](../contests/ABC240-C.md)（二択の列挙 O(2^N) → 集合で到達位置だけ保持 平均 O(Σ 到達数) → 到達可能性DP O(NX)・ちょうどXに着けるか）|
|[配るDP・もらうDP](../learning-notes/dp-practice.md#table)|O(NX)|到達表のどこを起点にするか|[二択から作るDP](../learning-notes/dp-practice.md#jump)（O(NX)・ジャンプでちょうどX。次の配列へ更新する）|
|[通り数DP](../learning-notes/dp-practice.md#ways)|O(NX)|同じ位置の経路数を足す|[paiza B185　L・O・V・E](../contests/paiza-B185.md)（位置の全探索 O(N⁴) → 部分列DP O(N)・位置の選び方の総数）|
|[最小費用DP](../learning-notes/dp-practice.md#minimum)|O(NX)|不可能は無限大、起点0|[ABC099 C　Strange Bank](notes.md#abc099-c)（O(N log N)・N円を作る最少回数）|
|[部分和DP](../learning-notes/dp-practice.md#skip)|O(NX)|スキップを残して選択を任意にする|[bit全探索](../learning-notes/08_bit.md)（O(N·2^N)・部分集合と部分集合和）|
|[頻出技術の選択表](../algorithms/common-techniques.md)|走査 O(N)・整列 O(N log N)|問題文と更新の有無から選ぶ|[制約と計算量の一覧](../learning-notes/cost.md)（走査 O(NQ)・準備後 O(Q log N)・20万の積と前処理、空間を比較）|
|[学習ノートの順序](../learning-notes/README.md)|走査 O(N)・探索 O(log N)|計算量からbit演算まで|[頻出技術の選択表](../algorithms/common-techniques.md)（走査 O(N)・整列 O(N log N)・問題文と更新の有無から選ぶ）|
|[茶色から緑色へ](../learning-notes/brown-to-green.md)|累積 O(N)・圧縮 O(N log N)|辞書・圧縮・累積・探索の使い分け|[連想配列と集合](../techniques/hash-maps-and-sets.md)（平均 O(N)・同じ値を選ぶ2要素の組数）|
|[二重ループの総和](../algorithms/complexity.md)|O(N+M)|票のグループの長さを合計|[ABC483 C　Second Choice Election](../contests/ABC483-C.md)（O(N+M)・候補ごとの当選者）|
|[計算量の見積もり](../learning-notes/09_complexity.md)|区間和 O(N+Q)・窓 O(N)|制約とコピーの負担|[制約と計算量の一覧](../learning-notes/cost.md)（走査 O(NQ)・準備後 O(Q log N)・20万の積と前処理、空間を比較）|
|[ソート](../algorithms/sorting.md)|O(N log N)|複数条件の順位をタプルで表す|[`sorted(a, key=...)`](../python/bisect.md#py-sorted)（最悪 O(N log N)・元の番号を残し複数条件で安定ソート）|
|[数列の並べ替え・最小交換回数](../techniques/swap-sorting.md)|順列 O(N)・ソート込み 平均 O(N log N)|交換操作を出力し、任意の目標配列へ最小回数で変換|[ABC350 C　Sort](../contests/ABC350-C.md)（逆引き辞書＋ソート 平均 O(N log N) → 逆引きリスト O(N) → 巡回置換 O(N)・昇順にする交換操作を出力）|
|[逆引き辞書・リストと位置管理](../techniques/inverse-positions.md)|構築 平均 O(N)・参照 平均 O(1)|値から添字を引き、交換と一緒に位置を更新する|[数列の並べ替え・最小交換回数](../techniques/swap-sorting.md)（順列 O(N)・ソート込み 平均 O(N log N)・交換操作を出力し、任意の目標配列へ最小回数で変換）|
|[マージソート](../learning-notes/01_sorting.md#merge-sort)|O(N log N)|半分ずつ整列し併合|[ソート](../algorithms/sorting.md)（O(N log N)・複数条件の順位をタプルで表す）|
|[二分探索](../learning-notes/02_binary_search.md)|各 O(log N)|昇順配列の境界4パターン|[`bisect_right(a, x)`](../python/bisect.md#py-bisect-right)（O(log N)・同じ値を通過して x 以下の個数を得る）|
|[動的計画法・フィボナッチ](../algorithms/dynamic-programming.md)|O(N)|隣り合う2項から次を作る|[二択から作るDP](../learning-notes/dp-practice.md#jump)（O(NX)・ジャンプでちょうどX。次の配列へ更新する）|
|[階段DP](../learning-notes/03_dp.md#stairs)|O(N)|最後の一歩で分けて経路を数える|[ABC129 C　Typical Stairs](notes.md#abc129-c)（O(N+M)・N段目への登り方）|
|[区間貪欲・交換法](../learning-notes/04_greedy.md)|O(N log N)|半開区間なら接してよい。閉区間の仕事と比較|[paizaの森 B相当　タスクスケジューリング](../contests/paiza-scheduling.md)（O(N log N)・重ならない仕事の最大件数）|
|[データ構造](../learning-notes/06_data_structures.md)|辞書 平均 O(1)・ヒープ O(log N)|繰り返す操作から選ぶ|[`heapq.heappush / heappop`](../python/tools.md#py-heap)（構築 O(N)・追加と削除 O(log N)・先頭 O(1)・最小値を繰り返し取り出す）|
|[整数数学](../learning-notes/07_math.md)|試し割り O(√N)・篩 O(N log log N)|素因数・合同式・組合せ|[`math.gcd(a, b)`](../python/numbers.md#py-gcd)（2整数で O(log(min(&#124;a&#124;,&#124;b&#124;)+2)) 回の剰余が目安・最大公約数を求める）|
|[bit全探索](../learning-notes/08_bit.md)|O(N·2^N)|部分集合と部分集合和|[部分和DP](../learning-notes/dp-practice.md#skip)（O(NX)・スキップを残して選択を任意にする）|
|[上位2要素](../techniques/top-two-values.md)|O(N)|最大を除くときの次点を持つ|[ABC483 C　Second Choice Election](../contests/ABC483-C.md)（O(N+M)・候補ごとの当選者）|
|[差分更新と復元](../techniques/partial-updates.md)|O(N+M)（選挙）|票の変更先だけを比較する|[ABC483 C　Second Choice Election](../contests/ABC483-C.md)（O(N+M)・候補ごとの当選者）|
|[同点処理](../techniques/tie-breaking.md)|数値2項の比較 O(1)|同票なら小さい番号を優先|[ABC483 C　Second Choice Election](../contests/ABC483-C.md)（O(N+M)・候補ごとの当選者）|
|[累積和](../techniques/prefix-sums-and-imos.md#prefix)|O(N+Q)|左端までの合計を引く|[自作予想D　Santa Claus and Snow](../contests/predictions/2026-christmas/D.md)（O(N log N)・届けられる範囲内の子供の人数の和を最大化）|
|[いもす法](../techniques/prefix-sums-and-imos.md#imos)|O(N+Q)|区間加算を両端の更新へ|[自作予想C　Christmas Illumination](../contests/predictions/2026-christmas/C.md)（逐次反転 O(NQ) → いもす法 O(N+Q)・最長の連続点灯数）|
|[連想配列と集合](../techniques/hash-maps-and-sets.md)|平均 O(N)|同じ値を選ぶ2要素の組数|[`dict.get(key, default)`](../python/dict.md#py-get)（平均 O(1)・キーがないときだけ既定値を返す）|
|[座標圧縮](../techniques/coordinate-compression.md)|O(N log N)|巨大な座標を順位へ変換|[ABC213 C　Reorder Cards](../contests/ABC213-C.md)（O(N log N)・残った座標を元の順で出す）|
|[区間マージ](../techniques/interval-merging.md)|O(N log N)|予約の和集合と被覆長|[予約の重なり](../learning-notes/basics.md#interval)（比較 O(1)・整列 O(N log N)・会議の端点、空き部屋・仕事選択と和集合の違い）|
|[しゃくとり法](../techniques/sliding-window-and-counting.md)|平均 O(N)|重複しない最長の連続区間|[連続区間の条件](../learning-notes/basics.md#window)（O(N²) → O(N)・負数で和の単調性が崩れる）|
|[探索の練習順](../learning-notes/graph-search-roadmap.md)|BFS O(V+E)・迷路 O(HW)|Level 1から5までの自作演習|[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う）|
|[問題文からグラフへ](../algorithms/dfs-bfs-modeling.md)|道 O(V+E)・迷路 O(HW)|頂点・辺・状態を決める|[探索の練習順](../learning-notes/graph-search-roadmap.md)（BFS O(V+E)・迷路 O(HW)・Level 1から5までの自作演習）|
|[探索コードの変形](../algorithms/dfs-bfs-transformations.md)|到達 O(V+E)・迷路 O(HW)|距離、親、状態を足す行|[問題文からグラフへ](../algorithms/dfs-bfs-modeling.md)（道 O(V+E)・迷路 O(HW)・頂点・辺・状態を決める）|
|[BFS・DFSの基本](../learning-notes/05_graph.md)|O(V+E)|キューとスタックを手で追う|[`collections.deque`](../python/tools.md#py-deque)（生成 O(N)・両端 各 O(1)・両端から入れて両端から取り出す）|
|[到達可能性](../algorithms/dfs-bfs-patterns.md#reachability)|O(V+E)|始点から最後の頂点へ|[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う）|
|[連結成分](../algorithms/dfs-bfs-patterns.md#components)|O(V+E)|未訪問から始める回数|[ABC284 C　Count Connected Components](../contests/ABC284-C.md)（DFS/BFS O(N+M) → Union-Find O(N+M α(N))・連結成分の数）|
|[グリッド探索](../algorithms/dfs-bfs-patterns.md#grid)|O(HW)|迷路で壁を避けて移動|[ABC088 D　Grid Repainting](notes.md#abc088-d)（O(HW)・残せる経路以外の最大マス数）|
|[経路復元](../algorithms/dfs-bfs-patterns.md#path)|O(V+E)|初回発見時の親をたどる|[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う）|
|[複数始点BFS](../algorithms/dfs-bfs-patterns.md#multi-source)|O(V+E)|最寄りの店や火元からの距離|[paiza B178　温度分布マップ](../contests/paiza-B178.md)（同時更新 O(NM(N+M)) → 多始点BFS O(NM)・各マスの確定温度）|

## 応用の解法

|名前|時間|主な内容|練習・関連|
|---|---|---|---|
|[ナップサックDP](../learning-notes/dp-practice.md#bag)|O(NW)|最大価値、個数制限による更新方向|[ABC153 E　Crested Ibis vs Monster](notes.md#abc153-e)（O(NH)・体力Hを削る最小消費）|
|[価値DP](../learning-notes/dp-practice.md#value)|O(NV)|価値合計ごとの最小重量に軸を替える|[ナップサックDP](../learning-notes/dp-practice.md#bag)（O(NW)・最大価値、個数制限による更新方向）|
|[直前の行動を残すDP](../learning-notes/dp-practice.md#last)|O(NA²)|同じ行動を続けない|[二択から作るDP](../learning-notes/dp-practice.md#jump)（O(NX)・ジャンプでちょうどX。次の配列へ更新する）|
|[DPの復元](../learning-notes/dp-practice.md#parent)|O(NX)|遷移元を保存して選択を逆にたどる|[二択から作るDP](../learning-notes/dp-practice.md#jump)（O(NX)・ジャンプでちょうどX。次の配列へ更新する）|
|[メモ化再帰](../learning-notes/dp-practice.md#memo)|O(NX)|必要な状態から二択を掘る|[二択から作るDP](../learning-notes/dp-practice.md#jump)（O(NX)・ジャンプでちょうどX。次の配列へ更新する）|
|[グリッドDP](../learning-notes/dp-practice.md#grid)|O(HW)|上と左から経路数を集める|[グリッド探索](../algorithms/dfs-bfs-patterns.md#grid)（O(HW)・迷路で壁を避けて移動）|
|[文字列DP・LCS](../learning-notes/dp-practice.md#string)|O(NM)|接頭辞の共通部分列の最長長|[部分列の数え上げ](../techniques/subsequence-counting.md)（O(NM)・目標M文字を後ろから更新）|
|[区間DP](../learning-notes/03_dp.md#interval-dp)|O(N³)|短い区間から併合費用を求める|[二択から作るDP](../learning-notes/dp-practice.md#jump)（O(NX)・ジャンプでちょうどX。次の配列へ更新する）|
|[bit DP](../learning-notes/dp-practice.md#bit)|O(N²·2^N)|訪問集合と終点の最短経路|[bit全探索](../learning-notes/08_bit.md)（O(N·2^N)・部分集合と部分集合和）|
|[DPの制約を変える](../learning-notes/dp-practice.md#scale)|二択 O(2^N)・表 O(NX)|疎な状態と半分全列挙|[価値DP](../learning-notes/dp-practice.md#value)（O(NV)・価値合計ごとの最小重量に軸を替える）|
|[最長増加部分列](../learning-notes/03_dp.md#method-lis)|O(N log N)|長さごとの末尾最小値|[`bisect_left(a, x)`](../python/bisect.md#py-bisect-left)（O(log N)・x 未満を数え、全体から引いて x 以上の個数を得る）|
|[部分列の数え上げ](../techniques/subsequence-counting.md)|O(NM)|目標M文字を後ろから更新|[paiza B185　L・O・V・E](../contests/paiza-B185.md)（位置の全探索 O(N⁴) → 部分列DP O(N)・位置の選び方の総数）|
|[2次元累積和](../techniques/prefix-sums-and-imos.md#rectangle)|O(HW+Q)|長方形を4隅で計算|[累積和](../techniques/prefix-sums-and-imos.md#prefix)（O(N+Q)・左端までの合計を引く）|
|[和がKの連続区間数](../techniques/sliding-window-and-counting.md#sum-k)|平均 O(N)|負数があっても過去の累積和を探せる|[`dict.get(key, default)`](../python/dict.md#py-get)（平均 O(1)・キーがないときだけ既定値を返す）|
|[出現位置の逆引き](../techniques/hash-maps-and-sets.md#positions)|平均 O(N+Q log N)|区間内の指定値の個数|[二分探索](../learning-notes/02_binary_search.md)（各 O(log N)・昇順配列の境界4パターン）|
|[セグメント木](../algorithms/segment-tree.md)|構築 O(N)・各 O(log N)|1点変更と区間最小値|[Fenwick木](../learning-notes/06_data_structures.md#method-fenwick)（各 O(log N)・1点加算と区間和）|
|[Fenwick木](../learning-notes/06_data_structures.md#method-fenwick)|各 O(log N)|1点加算と区間和|[PRACTICE2 B　Fenwick Tree](notes.md#practice2-b)（O((N+Q) log N)・都度の和）|
|[Union-Find](../algorithms/union-find.md)|各償却 O(α(N))|根を結合し成分を数える|[ABC284 C　Count Connected Components](../contests/ABC284-C.md)（DFS/BFS O(N+M) → Union-Find O(N+M α(N))・連結成分の数）|
|[辺削除と逆順処理](../algorithms/union-find.md#reverse-dsu)|O(N+M α(N))|削除を逆再生して追加する|[ABC120 D　Decayed Bridges](notes.md#abc120-d)（O(N+M α(N))・行き来できない島ペア数）|
|[Rollback Union-Find](../algorithms/union-find.md#rollback)|各結合 O(log N)|履歴で変更を戻す考え方|[Union-Find](../algorithms/union-find.md)（各償却 O(α(N))・根を結合し成分を数える）|
|[トポロジカルソート](../algorithms/graph-patterns.md#kahn)|O(V+E)|入次数0から依存順に処理|[ABC489 D　Christmas Wish Exchange](../contests/ABC489-D.md)（全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)・希望どおり交換できる最大人数）|
|[Warshall–Floyd](../algorithms/graph-patterns.md#floyd)|O(V³)|中継点を順に解禁する全点対距離|[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う）|
|[Kruskal法](../algorithms/graph-patterns.md#method-kruskal)|O(V+E log E)|辺を安い順に加えて全頂点を結ぶ|[Union-Find](../algorithms/union-find.md)（各償却 O(α(N))・根を結合し成分を数える）|
|[ダブリング](../algorithms/tree-and-doubling.md#doubling)|準備 O(N log(K+2))|K回後の移動先|[ABC488 D　Moving Rooms](../contests/ABC488-D.md)（全員のリストを移す O(N²) → 関数グラフ・ダブリング O(N log N)・いつか同じ場所に集まる組数）|
|[最小共通祖先](../algorithms/tree-and-doubling.md#method-lca)|準備 O(N log N)・各 O(log N)|木の距離を共通祖先で計算|[木のDFS](../algorithms/dfs-bfs-advanced.md#tree)（O(V+E)・子の終了後に部分木を集計）|
|[ランレングス圧縮](../algorithms/string-patterns.md#rle)|O(N)|同じ文字の連続を数える|[`list.count(x)`](../python/lists.md#py-count)（O(N)・指定値の出現回数）|
|[Z-algorithm](../algorithms/string-patterns.md#z)|O(N+M)|パターンの全出現位置|[`str.find(sub) / str.index(sub)`](../python/lists.md#py-find)（1文字なら O(L)・部分文字列の始まりを探す）|
|[木のDFS](../algorithms/dfs-bfs-advanced.md#tree)|O(V+E)|子の終了後に部分木を集計|[ABC138 D　Ki](notes.md#abc138-d)（O(N+Q)・全頂点の累計）|
|[3色DFS](../algorithms/dfs-bfs-advanced.md#cycle)|O(V+E)|探索中へ戻る有向閉路を発見|[関数グラフ](../learning-notes/basics.md#move)（1人 O(K)・閉路抽出 O(N)・部屋の一斉移動と交換、合流と閉路の違い）|
|[バックトラッキング](../algorithms/dfs-bfs-advanced.md#backtracking)|O(探索木の辺走査総数)|単純経路を全列挙し印を戻す|[たどり着けるか](../learning-notes/basics.md#walk)（O(V+E)・隣を列挙し訪問管理）|
|[二部グラフ判定](../algorithms/dfs-bfs-advanced.md#bipartite)|O(V+E)|隣を反対の色で塗る|[二部マッチング](../algorithms/bipartite-matching.md#basic-matching)（O(V(E+1))・増加道で組み替える）|
|[鍵付き状態BFS](../algorithms/dfs-bfs-states.md#key-state)|鍵1個 O(HW)|同じ場所を鍵の有無で分ける|[ABC487 C　Melonpan](../contests/ABC487-C.md)（O(N²)・端から端まで食べる最小マス数）|
|[0-1 BFS](../algorithms/dfs-bfs-states.md#zero-one)|O(V+E)|無料移動を先に処理|[`collections.deque`](../python/tools.md#py-deque)（生成 O(N)・両端 各 O(1)・両端から入れて両端から取り出す）|
|[方向つき探索](../algorithms/dfs-bfs-states.md#direction-state)|O(HW)|曲がる回数を最小にする|[0-1 BFS](../algorithms/dfs-bfs-states.md#zero-one)（O(V+E)・無料移動を先に処理）|
|[Dijkstra法](../learning-notes/05_graph.md#method-dijkstra)|O((V+E) log V)|非負重みの単純グラフで最短距離|[`heapq.heappush / heappop`](../python/tools.md#py-heap)（構築 O(N)・追加と削除 O(log N)・先頭 O(1)・最小値を繰り返し取り出す）|
|[二部マッチング](../algorithms/bipartite-matching.md#basic-matching)|O(V(E+1))|増加道で組み替える|[paiza S082　タイルの敷き詰め](../contests/paiza-S082.md)（O(HW√(HW))・重ならない最大配置）|
|[Hopcroft–Karp法](../algorithms/bipartite-matching.md#hopcroft-karp)|O((V+E)√V)|層を使って複数の増加道を探す|[paiza S082　タイルの敷き詰め](../contests/paiza-S082.md)（O(HW√(HW))・重ならない最大配置）|
|[最も近い値](../learning-notes/02_binary_search.md#demo-02-binary-search-nearest)|O(N log N+Q log N)|挿入位置の前と後を比べる|[二分探索](../learning-notes/02_binary_search.md)（各 O(log N)・昇順配列の境界4パターン）|
|[予算内の最大個数](../learning-notes/02_binary_search.md#demo-02-binary-search-budget)|O(N+Q log N)|累積和に対して境界を探す|[二分探索](../learning-notes/02_binary_search.md)（各 O(log N)・昇順配列の境界4パターン）|
|[再帰DFS](../learning-notes/05_graph.md#demo-05-graph-dfs)|O(V+E)|行きと帰りの順番を追う|[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う）|
|[反復DFS](../learning-notes/05_graph.md#demo-05-graph-stack)|O(V+E)|再帰と同じ順序を再現|[再帰DFS](../learning-notes/05_graph.md#demo-05-graph-dfs)（O(V+E)・行きと帰りの順番を追う）|
|[素数表と組合せ](../learning-notes/07_math.md#demo-07-math-sieve)|篩 O(N log log N)・階乗 O(N)|篩と合同式を前計算|[整数数学](../learning-notes/07_math.md)（試し割り O(√N)・篩 O(N log log N)・素因数・合同式・組合せ）|
|[部分集合の列挙](../learning-notes/08_bit.md#demo-08-bit-submask)|O(2^K) 回の更新|立ったKビットからさらに選ぶ|[bit全探索](../learning-notes/08_bit.md)（O(N·2^N)・部分集合と部分集合和）|
|[距離で辺を作る](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-virus)|O(N²)|感染者の近くの人を調べる|[ABC304 C　Virus](../contests/ABC304-C.md)（O(N²)・最後に感染した人の判定）|
