# 問題別の最初の一手

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

検索の言い換えと注意点は編集上の補足。解答ファイルや練習リンクだけから参加・提出・ACを推定しません。自作予想と教材の小例は公式の問題数に含めません。

N は要素・人数、Q は質問数、K は種類・選択数、X は目標値、U は値域上限。H×W は盤面、V と E は頂点・辺、M はもう一方の列や辺・票の数。個別の定義は各問題を参照。

空間は補助／入力保持込み。逐次処理では処理済みの行を保持しません。個別の更新・質問がない場合は1入力を直接処理する合計時間です。

[過去問の全件表](problems.md)

<a id="note-abc489-c"></a>

## ABC489 C　Meeting Room Reservation

[AtCoderの問題](https://atcoder.jp/contests/abc489/tasks/abc489_c) · [教材を開く](../contests/ABC489-C.md) · [ABC489　振り返り](../contests/ABC489.md)

**各室に予約が1件**　会議中ずっと空いている部屋の数。

- 最初の一手　予約が前で終わるか後で始まるかを1室で判定。
- 確認すること　R=S と L=E を含む。時刻は添字ではない。
- 時間　全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)。N室を開始・終了別に O(N log N) でソート。更新なし、Q問に各 O(log N)
- 空間　O(N)／O(N)

[予約の重なり](../learning-notes/basics.md#interval)（比較 O(1)・整列 O(N log N)・会議の端点、空き部屋・仕事選択と和集合の違い） · [`bisect_right(a, x)`](../python/bisect.md#py-bisect-right)（O(log N)・同じ値を通過して x 以下の個数を得る） · [`bisect_left(a, x)`](../python/bisect.md#py-bisect-left)（O(log N)・x 未満を数え、全体から引いて x 以上の個数を得る） · [自作予想D　Santa Claus and Snow](../contests/predictions/2026-christmas/D.md)（O(N log N)・届けられる範囲内の子供の人数の和を最大化） · [paizaの森 B相当　タスクスケジューリング](../contests/paiza-scheduling.md)（O(N log N)・重ならない仕事の最大件数）

<a id="note-abc489-d"></a>

## ABC489 D　Christmas Wish Exchange

[AtCoderの問題](https://atcoder.jp/contests/abc489/tasks/abc489_d) · [教材を開く](../contests/ABC489-D.md) · [ABC489　振り返り](../contests/ABC489.md)

**プレゼントの希望先は各人一つ**　希望どおり交換できる最大人数。

- 最初の一手　希望者ゼロの人を1人だけ外す。
- 確認すること　希望者がいた4も5が消えると外れる。
- 時間　全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)。N人の希望を O(N) で集計。取り出しと更新は各 O(1) を最大 N 回
- 空間　O(N)／O(N)

[関数グラフ](../learning-notes/basics.md#move)（1人 O(K)・閉路抽出 O(N)・部屋の一斉移動と交換、合流と閉路の違い） · [`collections.deque`](../python/tools.md#py-deque)（生成 O(N)・両端 各 O(1)・両端から入れて両端から取り出す） · [ABC488 D　Moving Rooms](../contests/ABC488-D.md)（全員のリストを移す O(N²) → 関数グラフ・ダブリング O(N log N)・いつか同じ場所に集まる組数） · [トポロジカルソート](../algorithms/graph-patterns.md#kahn)（O(V+E)・入次数0から依存順に処理）

<a id="note-abc488-d"></a>

## ABC488 D　Moving Rooms

[AtCoderの問題](https://atcoder.jp/contests/abc488/tasks/abc488_d) · [教材を開く](../contests/ABC488-D.md)

**部屋の全員が一斉移動**　いつか同じ場所に集まる組数。

- 最初の一手　合流後は分かれないので N 歩後の部屋で集計。
- 確認すること　同じ閉路でも位置がずれると会えない。
- 時間　全員のリストを移す O(N²) → 関数グラフ・ダブリング O(N log N)。N室を初期化。移動表の合成 O(N) を O(log N) 段
- 空間　O(N)／O(N)

[関数グラフ](../learning-notes/basics.md#move)（1人 O(K)・閉路抽出 O(N)・部屋の一斉移動と交換、合流と閉路の違い） · [ABC489 D　Christmas Wish Exchange](../contests/ABC489-D.md)（全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)・希望どおり交換できる最大人数） · [`list.extend(values)`](../python/lists.md#py-extend)（償却 O(M)・配列をまとめる。末尾に中身を順に足す） · [ダブリング](../algorithms/tree-and-doubling.md#doubling)（準備 O(N log(K+2))・K回後の移動先） · [`n*(n-1)//2`](../python/numbers.md#py-pairs)（O(1)・同じ部屋の2人の組数を数える）

<a id="note-paiza-work"></a>

## paizaの森 B相当　タスクスケジューリング

[paizaの問題](https://paiza.jp/works/mondai/forest_contest_008/forest_contest_008__task_scheduling) · [教材を開く](../contests/paiza-scheduling.md)

**両端を含む仕事の時間割**　重ならない仕事の最大件数。

- 最初の一手　終了が早い順に取る。
- 確認すること　次の開始 > 直前の終了。等号は不可。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[区間貪欲・交換法](../learning-notes/04_greedy.md)（O(N log N)・半開区間なら接してよい。閉区間の仕事と比較） · [予約の重なり](../learning-notes/basics.md#interval)（比較 O(1)・整列 O(N log N)・会議の端点、空き部屋・仕事選択と和集合の違い） · [ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）

<a id="note-prediction-d"></a>

## 自作予想D　Santa Claus and Snow

自作・非公式 · [教材を開く](../contests/predictions/2026-christmas/D.md)

**雪で移動距離が限られるサンタ**　届けられる範囲内の子供の人数の和を最大化。

- 最初の一手　最初の折り返しを決める。
- 確認すること　原点も必ず訪問済み。
- 時間　O(N log N)。N軒の累積和 O(N)、各端で O(log N)
- 空間　O(N)／O(N)

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数） · [累積和](../techniques/prefix-sums-and-imos.md#prefix)（O(N+Q)・左端までの合計を引く） · [`bisect_left(a, x)`](../python/bisect.md#py-bisect-left)（O(log N)・x 未満を数え、全体から引いて x 以上の個数を得る）

<a id="note-prediction-c"></a>

## 自作予想C　Christmas Illumination

自作・非公式 · [教材を開く](../contests/predictions/2026-christmas/C.md)

**電球をまとめて反転**　最長の連続点灯数。

- 最初の一手　区間の両端に回数の変化を記録。
- 確認すること　同じ始点は加算し末尾に番兵を置く。
- 時間　逐次反転 O(NQ) → いもす法 O(N+Q)。N灯の配列に Q 回各 O(1) で更新し O(N) で復元
- 空間　O(N)／O(N)

[いもす法](../techniques/prefix-sums-and-imos.md#imos)（O(N+Q)・区間加算を両端の更新へ） · [累積和](../techniques/prefix-sums-and-imos.md#prefix)（O(N+Q)・左端までの合計を引く）

<a id="note-abc487-b"></a>

## ABC487 B　D/vided by 2

[AtCoderの問題](https://atcoder.jp/contests/abc487/tasks/abc487_b) · [教材を開く](../contests/ABC487-B.md) · [ABC487　振り返り](reviews.md#abc487-review)

**半分ずつ減るパン**　満足度が目標以上になる最初の枚数。

- 最初の一手　1枚目で既に足りるか調べる。
- 確認すること　極限ちょうどは届かない。
- 時間　逐次加算 O(1)（最大8枚） → 等比数列 O(1)（最大8枚）。
- 空間　O(1)／O(1)

[WA・TLE・REを直す](../learning-notes/debug.md)（走査 O(N)・二重 O(N²)・添字・初期化・反例・総回数）

<a id="note-abc487-c"></a>

## ABC487 C　Melonpan

[AtCoderの問題](https://atcoder.jp/contests/abc487/tasks/abc487_c) · [教材を開く](../contests/ABC487-C.md) · [ABC487　振り返り](reviews.md#abc487-review)

**交互に硬さを変えて上下左右に移動**　端から端まで食べる最小マス数。

- 最初の一手　上下左右の移動で偶奇が反転する。
- 確認すること　始点を1個目に数える。
- 時間　O(N²)。N×N マスの各4近傍を高々1度処理
- 空間　O(N²)／O(N²)

[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う） · [鍵付き状態BFS](../algorithms/dfs-bfs-states.md#key-state)（鍵1個 O(HW)・同じ場所を鍵の有無で分ける）

<a id="note-abc487-e"></a>

## ABC487 E　D//v//sible

[AtCoderの問題](https://atcoder.jp/contests/abc487/tasks/abc487_e) · [教材を開く](../contests/ABC487-E.md) · [ABC487　振り返り](reviews.md#abc487-review)

**9を並べた整数の割り切れ方**　A の倍数で B の倍数でない K 番目の桁数。

- 最初の一手　余りを更新して周期 p を得る。
- 確認すること　共通の倍数を除外する。
- 時間　O(A+B+log(pK))。A,B の周期探索 O(A+B)、個数判定 O(1) を O(log(pK)) 回
- 空間　O(1)／O(1)

[答えの二分探索](../learning-notes/basics.md#answer)（O(log U) 回の判定・最大の可否を判定する） · [整数数学](../learning-notes/07_math.md)（試し割り O(√N)・篩 O(N log log N)・素因数・合同式・組合せ）

<a id="note-abc484-c"></a>

## ABC484 C　Move One Card

[AtCoderの問題](https://atcoder.jp/contests/abc484/tasks/abc484_c) · [教材を開く](../contests/C-Move-One-Card.md) · [ABC484　振り返り](reviews.md#abc484-review)

**カードを1枚抜いて挿す**　AをBにできるか。

- 最初の一手　最初と最後の不一致を囲む。
- 確認すること　中央のずれまで検証。
- 時間　O(N)。
- 空間　O(1)／O(N)

[ABC484 D　Move One Card Left](../techniques/count-distinct-left-moves.md)（全配列生成 O(N³) → 代表選択・頻度 O(N)・異なる結果の列の数）

<a id="note-abc484-d"></a>

## ABC484 D　Move One Card Left

[AtCoderの問題](https://atcoder.jp/contests/abc484/tasks/abc484_d) · [教材を開く](../techniques/count-distinct-left-moves.md)

**カード1枚を元か左に挿す**　異なる結果の列の数。

- 最初の一手　同じ値の連続部分は左端を代表にする。
- 確認すること　元の列も1通り。
- 時間　全配列生成 O(N³) → 代表選択・頻度 O(N)。
- 空間　O(N)／O(N)

[ABC484 C　Move One Card](../contests/C-Move-One-Card.md)（O(N)・AをBにできるか） · [種類ごとの数](../learning-notes/basics.md#frequency)（平均 O(N)・同じ入力で配列・辞書・Counterを比較）

<a id="note-abc483-c"></a>

## ABC483 C　Second Choice Election

[AtCoderの問題](https://atcoder.jp/contests/abc483/tasks/abc483_c) · [教材を開く](../contests/ABC483-C.md) · [ABC483　振り返り](reviews.md#abc483-review)

**1人が選挙を辞退**　候補ごとの当選者。

- 最初の一手　第一希望ごとに第二希望をまとめる。
- 確認すること　票を戻し、同票なら小さい番号。
- 時間　O(N+M)。N候補・M票を分類。1票の変更と復元は各 O(1)、全ケースで M 票
- 空間　O(N+M)／O(N+M)

[上位2要素](../techniques/top-two-values.md)（O(N)・最大を除くときの次点を持つ） · [差分更新と復元](../techniques/partial-updates.md)（O(N+M)（選挙）・票の変更先だけを比較する） · [同点処理](../techniques/tie-breaking.md)（数値2項の比較 O(1)・同票なら小さい番号を優先）

<a id="note-abc350-c"></a>

## ABC350 C　Sort

[AtCoderの問題](https://atcoder.jp/contests/abc350/tasks/abc350_c) · [教材を開く](../contests/ABC350-C.md) · [ABC350　振り返り](reviews.md#abc350-review)

**1〜Nの順列で任意の2位置を交換**　昇順にする交換操作を出力。

- 最初の一手　現在の値を目的地に送る。
- 確認すること　値の現在位置と目的地を区別し、各ペアを i < j で出す。
- 時間　逆引き辞書＋ソート 平均 O(N log N) → 逆引きリスト O(N) → 巡回置換 O(N)。
- 空間　記録を除き O(1)／O(N)

[数列の並べ替え・最小交換回数](../techniques/swap-sorting.md)（順列 O(N)・ソート込み 平均 O(N log N)・交換操作を出力し、任意の目標配列へ最小回数で変換） · [逆引き辞書・リストと位置管理](../techniques/inverse-positions.md)（構築 平均 O(N)・参照 平均 O(1)・値から添字を引き、交換と一緒に位置を更新する） · [`a[i], a[j] = a[j], a[i]`](../python/lists.md#py-swap)（O(1)・リストの2要素を交換する）

<a id="note-abc304-c"></a>

## ABC304 C　Virus

[AtCoderの問題](https://atcoder.jp/contests/abc304/tasks/abc304_c) · [教材を開く](../contests/ABC304-C.md) · [ABC304　振り返り](reviews.md#abc304-review)

**人から人へ距離以内で感染**　最後に感染した人の判定。

- 最初の一手　感染者をキューに入れ全員との距離の二乗を比較。
- 確認すること　二次感染も処理する。
- 時間　O(N²)。
- 空間　O(N)／O(N)

[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う） · [`collections.deque`](../python/tools.md#py-deque)（生成 O(N)・両端 各 O(1)・両端から入れて両端から取り出す）

<a id="note-abc284-c"></a>

## ABC284 C　Count Connected Components

[AtCoderの問題](https://atcoder.jp/contests/abc284/tasks/abc284_c) · [教材を開く](../contests/ABC284-C.md) · [ABC284　振り返り](reviews.md#abc284-review)

**無向グラフに孤立点もある**　連結成分の数。

- 最初の一手　異なる根を結んだ時だけ成分数を減らす。
- 確認すること　parent の生の値と根を混同しない。
- 時間　DFS/BFS O(N+M) → Union-Find O(N+M α(N))。N頂点、M辺を各償却 O(α(N)) で統合。辺を逐次読めば合計 O(N) 空間
- 空間　O(N)／O(N)（辺は逐次処理）

[Union-Find](../algorithms/union-find.md)（各償却 O(α(N))・根を結合し成分を数える） · [連結成分](../algorithms/dfs-bfs-patterns.md#components)（O(V+E)・未訪問から始める回数）

<a id="note-abc240-c"></a>

## ABC240 C　Jumping Takahashi

[AtCoderの問題](https://atcoder.jp/contests/abc240/tasks/abc240_c) · [教材を開く](../contests/ABC240-C.md) · [ABC240　振り返り](reviews.md#abc240-review)

**各回必ず二択でジャンプ**　ちょうどXに着けるか。

- 最初の一手　段階ごとに次の配列を空にする。
- 確認すること　内側の更新で前の状態を失わない。
- 時間　二択の列挙 O(2^N) → 集合で到達位置だけ保持 平均 O(Σ 到達数) → 到達可能性DP O(NX)。N段、目標 X まで各位置を2遷移。入力を1段ずつ読めば O(X) 空間
- 空間　O(X)／O(N+X)

[二択から作るDP](../learning-notes/dp-practice.md#jump)（O(NX)・ジャンプでちょうどX。次の配列へ更新する） · [配るDP・もらうDP](../learning-notes/dp-practice.md#table)（O(NX)・到達表のどこを起点にするか）

<a id="note-abc231-c"></a>

## ABC231 C　Counting 2

[AtCoderの問題](https://atcoder.jp/contests/abc231/tasks/abc231_c) · [教材を開く](../contests/ABC231-C.md) · [ABC231　振り返り](reviews.md#abc231-review)

**身長の下限が何度も変わる**　指定値以上の人数。

- 最初の一手　未満の個数を全体から引く。
- 確認すること　重複を飛ばさない。
- 時間　毎回走査 O(NQ) → ソート・二分探索 O((N+Q) log N)。N人を O(N log N) で整列、Q問に各 O(log N)
- 空間　O(N)／O(N)

[`bisect_left(a, x)`](../python/bisect.md#py-bisect-left)（O(log N)・x 未満を数え、全体から引いて x 以上の個数を得る） · [ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）

<a id="note-abc213-c"></a>

## ABC213 C　Reorder Cards

[AtCoderの問題](https://atcoder.jp/contests/abc213/tasks/abc213_c) · [教材を開く](../contests/ABC213-C.md) · [ABC213　振り返り](reviews.md#abc213-review)

**カードのない行と列を消す**　残った座標を元の順で出す。

- 最初の一手　行と列を別々に順位に変える。
- 確認すること　同じ行は同順位。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[座標圧縮](../techniques/coordinate-compression.md)（O(N log N)・巨大な座標を順位へ変換） · [`d[key] = value`](../python/dict.md#py-dict)（1件 平均 O(1)・全走査 O(K)・辞書に追加・更新する）

<a id="note-paiza-b178"></a>

## paiza B178　温度分布マップ

paiza · [教材を開く](../contests/paiza-B178.md) · [paiza　振り返り](reviews.md#paiza-review)

**センサーから温度を同時に伝える**　各マスの確定温度。

- 最初の一手　N行M列で確定時刻ごとに処理。
- 確認すること　0℃を未確定にしない。
- 時間　同時更新 O(NM(N+M)) → 多始点BFS O(NM)。
- 空間　O(NM)／O(NM)

[複数始点BFS](../algorithms/dfs-bfs-patterns.md#multi-source)（O(V+E)・最寄りの店や火元からの距離）

<a id="note-paiza-b185"></a>

## paiza B185　L・O・V・E

paiza · [教材を開く](../contests/paiza-B185.md) · [paiza　振り返り](reviews.md#paiza-review)

**文字を飛ばしてLOVEを作る**　位置の選び方の総数。

- 最初の一手　途中までできた文字数ごとに足す。
- 確認すること　同じ位置を使い回さない。
- 時間　位置の全探索 O(N⁴) → 部分列DP O(N)。
- 空間　O(1)／O(N)

[部分列の数え上げ](../techniques/subsequence-counting.md)（O(NM)・目標M文字を後ろから更新）

<a id="note-paiza-s082"></a>

## paiza S082　タイルの敷き詰め

paiza · [教材を開く](../contests/paiza-S082.md) · [paiza　振り返り](reviews.md#paiza-review)

**空きマスに2マスのタイルを置く**　重ならない最大配置。

- 最初の一手　H行W列を市松に分ける。
- 確認すること　連結だけでは組数は決まらない。
- 時間　O(HW√(HW))。
- 空間　O(HW)／O(HW)

[二部マッチング](../algorithms/bipartite-matching.md#basic-matching)（O(V(E+1))・増加道で組み替える） · [Hopcroft–Karp法](../algorithms/bipartite-matching.md#hopcroft-karp)（O((V+E)√V)・層を使って複数の増加道を探す）

<a id="abc061-c"></a>

## ABC061 C　Big Array

[AtCoderの問題](https://atcoder.jp/contests/abc061/tasks/abc061_c) · [元の練習欄](../learning-notes/02_binary_search.md#practice-abc061-c)

**同じ値が何個も並ぶ**　K番目の値。

- 最初の一手　小さい値から個数をKから引く。
- 確認すること　配列を実際に展開しない。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[二分探索](../learning-notes/02_binary_search.md)（各 O(log N)・昇順配列の境界4パターン）

<a id="abc070-c"></a>

## ABC070 C　Multiple Clocks

[AtCoderの問題](https://atcoder.jp/contests/abc070/tasks/abc070_c) · [元の練習欄](../learning-notes/07_math.md#practice-abc070-c)

**周期の違う時計**　同時に鳴る最初の正の時刻。

- 最初の一手　各周期を順にlcmへ畳む。
- 確認すること　Aは最大周期。大整数の演算費は別。
- 時間　O(N log A)。
- 空間　O(1)／O(N)

[整数数学](../learning-notes/07_math.md)（試し割り O(√N)・篩 O(N log log N)・素因数・合同式・組合せ）

<a id="abc084-d"></a>

## ABC084 D　2017-like Number

[AtCoderの問題](https://atcoder.jp/contests/abc084/tasks/abc084_d) · [元の練習欄](../learning-notes/07_math.md#practice-abc084-d)

**特殊な奇素数へのQ問**　範囲内の個数。

- 最初の一手　上限Xまで素数表と条件の累積和を作る。
- 確認すること　1は素数でない。各問O(1)。
- 時間　O(X log log X+Q)。
- 空間　O(X)／O(X)

[累積和](../techniques/prefix-sums-and-imos.md#prefix)（O(N+Q)・左端までの合計を引く）

<a id="abc085-c"></a>

## ABC085 C　Otoshidama

[AtCoderの問題](https://atcoder.jp/contests/abc085/tasks/abc085_c) · [元の練習欄](../learning-notes/09_complexity.md#practice-abc085-c)

**3種類の紙幣**　合計額とN枚を満たす内訳。

- 最初の一手　2種類を決め残りを引く。
- 確認すること　0枚も含める。
- 時間　O(N²)。
- 空間　O(1)／O(1)

[2人を選ぶ](../learning-notes/basics.md#pairs)（O(N²) → 平均 O(N)・和がXの異なる添字を過去の頻度で数える）

<a id="abc085-d"></a>

## ABC085 D　Katana Thrower

[AtCoderの問題](https://atcoder.jp/contests/abc085/tasks/abc085_d) · [元の練習欄](../learning-notes/04_greedy.md#practice-abc085-d)

**刀で斬るか投げる**　敵を倒す最小手数。

- 最初の一手　最強の通常攻撃より強い投げを並べる。
- 確認すること　同じ刀を二度投げない。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[区間貪欲・交換法](../learning-notes/04_greedy.md)（O(N log N)・半開区間なら接してよい。閉区間の仕事と比較）

<a id="abc088-b"></a>

## ABC088 B　Card Game for Two

[AtCoderの問題](https://atcoder.jp/contests/abc088/tasks/abc088_b) · [元の練習欄](../learning-notes/01_sorting.md#practice-abc088-b)

**2人で交互にカードを取る**　最適な得点差。

- 最初の一手　大きい順に交互に足し引き。
- 確認すること　奇数枚の最後は先手。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[ソート](../algorithms/sorting.md)（O(N log N)・複数条件の順位をタプルで表す）

<a id="abc088-d"></a>

## ABC088 D　Grid Repainting

[AtCoderの問題](https://atcoder.jp/contests/abc088/tasks/abc088_d) · [元の練習欄](../learning-notes/05_graph.md#practice-abc088-d)

**迷路で余った白マスを塗る**　残せる経路以外の最大マス数。

- 最初の一手　白マス数から最短経路のマス数を引く。
- 確認すること　歩数に始点を足す。未到達は別。
- 時間　O(HW)。
- 空間　O(HW)／O(HW)

[グリッド探索](../algorithms/dfs-bfs-patterns.md#grid)（O(HW)・迷路で壁を避けて移動）

<a id="abc099-c"></a>

## ABC099 C　Strange Bank

[AtCoderの問題](https://atcoder.jp/contests/abc099/tasks/abc099_c) · [元の練習欄](../learning-notes/03_dp.md#practice-abc099-c)

**1と6・9のべきで引き出す**　N円を作る最少回数。

- 最初の一手　金額0を0回にして小さい額から試す。
- 確認すること　大きい硬貨優先に根拠はない。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[最小費用DP](../learning-notes/dp-practice.md#minimum)（O(NX)・不可能は無限大、起点0）

<a id="abc120-d"></a>

## ABC120 D　Decayed Bridges

[AtCoderの問題](https://atcoder.jp/contests/abc120/tasks/abc120_d) · [元の練習欄](../algorithms/union-find.md#practice-abc120-d)

**橋が順番に落ちる**　行き来できない島ペア数。

- 最初の一手　空から戻し成分サイズの積を引く。
- 確認すること　同じ根では引かない。
- 時間　O(N+M α(N))。
- 空間　O(N)／O(N+M)

[辺削除と逆順処理](../algorithms/union-find.md#reverse-dsu)（O(N+M α(N))・削除を逆再生して追加する）

<a id="abc127-d"></a>

## ABC127 D　Integer Cards

[AtCoderの問題](https://atcoder.jp/contests/abc127/tasks/abc127_d) · [元の練習欄](../learning-notes/04_greedy.md#practice-abc127-d)

**カードを高い数に交換**　総和の最大値。

- 最初の一手　候補の値と枚数をまとめ大きい順にN枚取る。
- 確認すること　M件の回数分を展開しない。
- 時間　O((N+M) log(N+M))。
- 空間　O(N+M)／O(N+M)

[区間貪欲・交換法](../learning-notes/04_greedy.md)（O(N log N)・半開区間なら接してよい。閉区間の仕事と比較）

<a id="abc128-c"></a>

## ABC128 C　Switches

[AtCoderの問題](https://atcoder.jp/contests/abc128/tasks/abc128_c) · [元の練習欄](../learning-notes/08_bit.md#practice-abc128-c)

**N個のスイッチとM個の電球**　全点灯になる操作数。

- 最初の一手　オンの集合を列挙して各電球の偶奇を見る。
- 確認すること　すべてオフも候補。
- 時間　O(2^N NM)。
- 空間　O(N)／O(NM)

[bit全探索](../learning-notes/08_bit.md)（O(N·2^N)・部分集合と部分集合和）

<a id="abc129-c"></a>

## ABC129 C　Typical Stairs

[AtCoderの問題](https://atcoder.jp/contests/abc129/tasks/abc129_c) · [元の練習欄](../learning-notes/03_dp.md#practice-abc129-c)

**壊れた階段**　N段目への登り方。

- 最初の一手　0段目を1通りにして壊れたM段を飛ばす。
- 確認すること　壊れた段から配らない。
- 時間　O(N+M)。
- 空間　O(N)／O(N+M)

[階段DP](../learning-notes/03_dp.md#stairs)（O(N)・最後の一歩で分けて経路を数える）

<a id="abc130-d"></a>

## ABC130 D　Enough Array

[AtCoderの問題](https://atcoder.jp/contests/abc130/tasks/abc130_d) · [元の練習欄](../learning-notes/09_complexity.md#practice-abc130-d)

**正の数が続く**　和がK以上の連続区間数。

- 最初の一手　最初に届く右端から後ろをまとめて数える。
- 確認すること　負数で単調性が失われる。
- 時間　O(N)。
- 空間　O(1)／O(N)

[連続区間の条件](../learning-notes/basics.md#window)（O(N²) → O(N)・負数で和の単調性が崩れる）

<a id="abc132-c"></a>

## ABC132 C　Divide the Problems

[AtCoderの問題](https://atcoder.jp/contests/abc132/tasks/abc132_c) · [元の練習欄](../learning-notes/01_sorting.md#practice-abc132-c)

**難易度を同数ずつに分割**　境界の選び方。

- 最初の一手　中央2値の差を取る。
- 確認すること　同値なら0。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[ソート](../algorithms/sorting.md)（O(N log N)・複数条件の順位をタプルで表す）

<a id="abc138-d"></a>

## ABC138 D　Ki

[AtCoderの問題](https://atcoder.jp/contests/abc138/tasks/abc138_d) · [元の練習欄](../learning-notes/05_graph.md#practice-abc138-d)

**部分木ごとに加点**　全頂点の累計。

- 最初の一手　Q回の加点を起点に集め親から子へ流す。
- 確認すること　頂点番号は親子順とは限らない。
- 時間　O(N+Q)。
- 空間　O(N)／O(N+Q)

[木のDFS](../algorithms/dfs-bfs-advanced.md#tree)（O(V+E)・子の終了後に部分木を集計）

<a id="abc141-d"></a>

## ABC141 D　Powerful Discount Tickets

[AtCoderの問題](https://atcoder.jp/contests/abc141/tasks/abc141_d) · [元の練習欄](../learning-notes/06_data_structures.md#practice-abc141-d)

**N品にM枚の割引券**　会計の最小値。

- 最初の一手　最大価格を取り半額にして戻す。
- 確認すること　負号を戻してから整数除算。
- 時間　O(N+M log N)。
- 空間　O(N)／O(N)

[`heapq.heappush / heappop`](../python/tools.md#py-heap)（構築 O(N)・追加と削除 O(log N)・先頭 O(1)・最小値を繰り返し取り出す）

<a id="abc142-c"></a>

## ABC142 C　Go to School

[AtCoderの問題](https://atcoder.jp/contests/abc142/tasks/abc142_c) · [元の練習欄](../learning-notes/01_sorting.md#practice-abc142-c)

**到着順が生徒ごとに分かる**　来た順の番号。

- 最初の一手　順位を添字にして生徒番号を入れる。
- 確認すること　順列だから重複しない。
- 時間　O(N)。
- 空間　O(N)／O(N)

[ソート](../algorithms/sorting.md)（O(N log N)・複数条件の順位をタプルで表す）

<a id="abc146-c"></a>

## ABC146 C　Buy an Integer

[AtCoderの問題](https://atcoder.jp/contests/abc146/tasks/abc146_c) · [元の練習欄](../learning-notes/02_binary_search.md#practice-abc146-c)

**桁数にも料金がかかる**　予算以内の最大整数。

- 最初の一手　上限Uまで購入可否を判定。
- 確認すること　0個と上限を含める。桁数計算の費用に注意。
- 時間　O(log U) 回の判定。
- 空間　O(1)／O(1)

[答えの二分探索](../learning-notes/basics.md#answer)（O(log U) 回の判定・最大の可否を判定する）

<a id="abc147-c"></a>

## ABC147 C　HonestOrUnkind2

[AtCoderの問題](https://atcoder.jp/contests/abc147/tasks/abc147_c) · [元の練習欄](../learning-notes/08_bit.md#practice-abc147-c)

**人々の証言**　矛盾しない正直者の最大数。

- 最初の一手　正直者の集合だけを仮定。
- 確認すること　それ以外は本当のことを言ってもよい。
- 時間　O(N²·2^N)。
- 空間　O(N)／O(N²)

[bit全探索](../learning-notes/08_bit.md)（O(N·2^N)・部分集合と部分集合和）

<a id="abc147-d"></a>

## ABC147 D　Xor Sum 4

[AtCoderの問題](https://atcoder.jp/contests/abc147/tasks/abc147_d) · [元の練習欄](../learning-notes/08_bit.md#practice-abc147-d)

**全ペアの排他的論理和**　XORの合計。

- 最初の一手　各桁の0と1の個数を掛ける。
- 確認すること　B桁。重みは2のべき。
- 時間　O(NB)。
- 空間　O(B)／O(N+B)

[bit全探索](../learning-notes/08_bit.md)（O(N·2^N)・部分集合と部分集合和）

<a id="abc153-e"></a>

## ABC153 E　Crested Ibis vs Monster

[AtCoderの問題](https://atcoder.jp/contests/abc153/tasks/abc153_e) · [元の練習欄](../learning-notes/03_dp.md#practice-abc153-e)

**魔法を何度でも使う**　体力Hを削る最小消費。

- 最初の一手　ダメージH以上はHにまとめる。
- 確認すること　N種類を再使用できる。
- 時間　O(NH)。
- 空間　O(H)／O(N+H)

[ナップサックDP](../learning-notes/dp-practice.md#bag)（O(NW)・最大価値、個数制限による更新方向）

<a id="abc156-d"></a>

## ABC156 D　Bouquet

[AtCoderの問題](https://atcoder.jp/contests/abc156/tasks/abc156_d) · [元の練習欄](../learning-notes/07_math.md#practice-abc156-d)

**花束から2種類の本数を除く**　許された選び方。

- 最初の一手　全体の2^Nから空と本数a,bを除く。
- 確認すること　法Pで割るときは逆元を使う。
- 時間　O(a+b+log N+log P)。
- 空間　O(1)／O(1)

[整数数学](../learning-notes/07_math.md)（試し割り O(√N)・篩 O(N log log N)・素因数・合同式・組合せ）

<a id="abc160-e"></a>

## ABC160 E　Red and Green Apples

[AtCoderの問題](https://atcoder.jp/contests/abc160/tasks/abc160_e) · [元の練習欄](../learning-notes/04_greedy.md#practice-abc160-e)

**色を選べるリンゴ**　おいしさの最大和。

- 最初の一手　各色の上限までと無色を合わせ上位を取る。
- 確認すること　Nは全個数。先に色上限を守る。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[区間貪欲・交換法](../learning-notes/04_greedy.md)（O(N log N)・半開区間なら接してよい。閉区間の仕事と比較）

<a id="abc229-e"></a>

## ABC229 E　Graph Destruction

[AtCoderの問題](https://atcoder.jp/contests/abc229/tasks/abc229_e) · [元の練習欄](../algorithms/union-find.md#practice-abc229-e)

**頂点が順に消える**　削除後の成分数。

- 最初の一手　逆順に頂点を有効化。
- 確認すること　無効な頂点を数えない。
- 時間　O(N+M α(N))。
- 空間　O(N+M)／O(N+M)

[辺削除と逆順処理](../algorithms/union-find.md#reverse-dsu)（O(N+M α(N))・削除を逆再生して追加する）

<a id="abc264-e"></a>

## ABC264 E　Blackout 2

[AtCoderの問題](https://atcoder.jp/contests/abc264/tasks/abc264_e) · [元の練習欄](../algorithms/union-find.md#practice-abc264-e)

**送電線の切断**　給電中の都市数。

- 最初の一手　発電所をまとめQ回の切断を逆順に戻す。
- 確認すること　Vは都市と発電所。発電所を答えから引く。
- 時間　O(V+(E+Q) α(V))。
- 空間　O(V+E)／O(V+E+Q)

[辺削除と逆順処理](../algorithms/union-find.md#reverse-dsu)（O(N+M α(N))・削除を逆再生して追加する）

<a id="practice2-a"></a>

## PRACTICE2 A　Disjoint Set Union

[AtCoderの問題](https://atcoder.jp/contests/practice2/tasks/practice2_a) · [元の練習欄](../learning-notes/06_data_structures.md#practice-practice2-a)

**辺追加と質問**　2点が連結か。

- 最初の一手　同じ根か確認。Q回を逐次処理。
- 確認すること　統合は根同士。
- 時間　O(N+Q α(N))。
- 空間　O(N)／O(N)

[Union-Find](../algorithms/union-find.md)（各償却 O(α(N))・根を結合し成分を数える）

<a id="practice2-b"></a>

## PRACTICE2 B　Fenwick Tree

[AtCoderの問題](https://atcoder.jp/contests/practice2/tasks/practice2_b) · [元の練習欄](../learning-notes/06_data_structures.md#practice-practice2-b)

**点加算と半開区間**　都度の和。

- 最初の一手　N件の登録とQ回の更新・質問を各対数時間で処理。
- 確認すること　右端を含めない。
- 時間　O((N+Q) log N)。
- 空間　O(N)／O(N)

[Fenwick木](../learning-notes/06_data_structures.md#method-fenwick)（各 O(log N)・1点加算と区間和）

<a id="abc484-a"></a>

## ABC484 A　Chocolate Bar Count

[AtCoderの問題](https://atcoder.jp/contests/abc484/tasks/abc484_a)

**板チョコの行と列を取る**　残る片数。

- 最初の一手　残る高さと幅を掛ける。
- 確認すること　交差部分を二重に引かない。
- 時間　O(1)。
- 空間　O(1)／O(1)

[条件を満たす数](../learning-notes/basics.md#count)（O(N)・何個か聞かれたら1回走査）

<a id="abc484-b"></a>

## ABC484 B　Nineball

[AtCoderの問題](https://atcoder.jp/contests/abc484/tasks/abc484_b)

**卓上にK個の球**　次に狙う番号。

- 最初の一手　9が残れば最小番号。
- 確認すること　9がなければ終了。
- 時間　O(K)。
- 空間　O(1)／O(K)

[`min(a)`](../python/numbers.md#py-min)（O(N)・一番小さい値を探す）

<a id="abc487-a"></a>

## ABC487 A　Inch

[AtCoderの問題](https://atcoder.jp/contests/abc487/tasks/abc487_a)

**インチとセンチ**　身長比較。

- 最初の一手　254A と 100B を比べる。
- 確認すること　単位をそろえる。
- 時間　O(1)。
- 空間　O(1)／O(1)

[`int(s)`](../python/input.md#py-int)（通常の整数 O(1)・整数1個を受け取る）

<a id="abc487-d"></a>

## ABC487 D　Two stamps

[AtCoderの問題](https://atcoder.jp/contests/abc487/tasks/abc487_d)

**図形を平行移動して2回まで押す**　目標集合を作れるか。

- 最初の一手　辞書順の両端を合わせた2候補の和集合を検査。
- 確認すること　最小・最大の移動量は各端の差。余計な点も不可。
- 時間　平均 O(N+M)。
- 空間　O(N+M)／O(N+M)

[`set(a) / set.add(x)`](../python/dict.md#py-set)（生成 平均 O(N)・追加 平均 O(1)・重複を消して登録・存在確認）

<a id="abc487-f"></a>

## ABC487 F　Uninchet

[AtCoderの問題](https://atcoder.jp/contests/abc487/tasks/abc487_f)

**頂点で一度にK辺まで塗る**　木全体の最小費用。

- 最初の一手　親辺を担当するかで2状態。子の費用差を昇順に足し担当本数を試す。
- 確認すること　操作回数は担当本数をKで切り上げる。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[木のDFS](../algorithms/dfs-bfs-advanced.md#tree)（O(V+E)・子の終了後に部分木を集計）

<a id="abc487-g"></a>

## ABC487 G　D///v///s///ble

[AtCoderの問題](https://atcoder.jp/contests/abc487/tasks/abc487_g)

**倍数の位置に必要な個数を置く**　最短の長さ。

- 最初の一手　長さU以下で各部分集合の倍数の和集合の大きさを包除と部分集合和変換で求める。
- 確認すること　Hall条件で必要数と比較。LCMは上限を超えたら打ち切る。
- 時間　O(N·2^N log U)。
- 空間　O(2^N)／O(2^N)

[bit全探索](../learning-notes/08_bit.md)（O(N·2^N)・部分集合と部分集合和）

<a id="abc488-a"></a>

## ABC488 A　AB

[AtCoderの問題](https://atcoder.jp/contests/abc488/tasks/abc488_a)

**2文字ずつの文字列**　順に選んでUを作れるか。

- 最初の一手　Uの先頭はS、次はTにあるか。
- 確認すること　順を入れ替えない。
- 時間　O(1)。
- 空間　O(1)／O(1)

[`key in d`](../python/dict.md#py-in)（キー 平均 O(1)・値 O(K)・キーが存在するか確認）

<a id="abc488-b"></a>

## ABC488 B　Abstract

[AtCoderの問題](https://atcoder.jp/contests/abc488/tasks/abc488_b)

**英小文字が重複**　各文字を一度だけ出力。

- 最初の一手　setに入れjoinする。
- 確認すること　順不同。出現回数は失われる。
- 時間　平均 O(N)。
- 空間　O(26)／O(N)

[`set(a) / set.add(x)`](../python/dict.md#py-set)（生成 平均 O(N)・追加 平均 O(1)・重複を消して登録・存在確認）

<a id="abc488-c"></a>

## ABC488 C　Swap to Gather 2

[AtCoderの問題](https://atcoder.jp/contests/abc488/tasks/abc488_c)

**離れた1を交換してかたまりにする**　最小交換回数。

- 最初の一手　1の総数と同じ長さの窓内の0を最小化。
- 確認すること　窓から出るものと入るものを両方反映。
- 時間　O(N)。
- 空間　O(1)／O(N)

[連続区間の条件](../learning-notes/basics.md#window)（O(N²) → O(N)・負数で和の単調性が崩れる）

<a id="abc488-e"></a>

## ABC488 E　High Average Segments

[AtCoderの問題](https://atcoder.jp/contests/abc488/tasks/abc488_e)

**連続区間の平均**　小さい方からK番目の床。

- 最初の一手　値域上限U。候補xを全要素から引いた累積和の逆転数で平均がx未満の個数を求める。
- 確認すること　K未満個となる最大の整数x。両端2値の平均とは違う。
- 時間　O(N log N log U)。
- 空間　O(N)／O(N)

[Fenwick木](../learning-notes/06_data_structures.md#method-fenwick)（各 O(log N)・1点加算と区間和）

<a id="abc488-f"></a>

## ABC488 F　Visible Numbers

[AtCoderの問題](https://atcoder.jp/contests/abc488/tasks/abc488_f)

**表裏を選ぶカード**　見える種類数の二乗の期待値。

- 最初の一手　各値の未出現確率を求め独立とした二乗和から同じカード上の異なる値のペアを補正。
- 確認すること　共通カードがあれば両方未出現は0。組は重複除去し両面同値は必ず出現。
- 時間　平均 O(N)。
- 空間　O(N)／O(N)

[`d[key] = value`](../python/dict.md#py-dict)（1件 平均 O(1)・全走査 O(K)・辞書に追加・更新する）

<a id="abc488-g"></a>

## ABC488 G　Simple Math ?

[AtCoderの問題](https://atcoder.jp/contests/abc488/tasks/abc488_g)

**平方根の倍数**　床の総和。

- 最初の一手　各項を isqrt(A*i*i) で正確に求める。
- 確認すること　T件の各N項。最大入力には別途高速化が必要。
- 時間　O(TN) 回の isqrt。
- 空間　O(1)／O(1)

[`math.isqrt(n)`](../python/numbers.md#py-isqrt)（固定幅 O(1)・多倍長は桁数依存・平方根の床を整数で得る）

<a id="note-demo-bipartite-matching-matching"></a>

## 小規模な二部グラフをDFSで解く

教材の小例 · [教材を開く](../algorithms/bipartite-matching.md#demo-bipartite-matching-matching)

**二部マッチング**　増加道で組み替える。

- 最初の一手　増加道で組み替える。
- 確認すること　前の探索の印を使い回すと組み替えを見落とす。
- 時間　O(V(E+1))。
- 空間　O(V)／O(V+E)

[二部マッチング](../algorithms/bipartite-matching.md#basic-matching)（O(V(E+1))・増加道で組み替える）

<a id="note-drill-bipartite-matching-matching"></a>

## Level 4：seenを新しい探索ごとに区別しないと、例の2組目を作れる？

教材の小例 · [教材を開く](../algorithms/bipartite-matching.md#drill-bipartite-matching-matching)

**二部マッチング**　増加道で組み替える。

- 最初の一手　増加道で組み替える。
- 確認すること　前の探索の印を使い回すと組み替えを見落とす。
- 時間　O(V(E+1))。
- 空間　O(V)／O(V+E)

[二部マッチング](../algorithms/bipartite-matching.md#basic-matching)（O(V(E+1))・増加道で組み替える）

<a id="note-drill-bipartite-matching-hopcroft"></a>

## Level 5：基本DFSで1回ずつ増やす方法を、最大9万マスへそのまま使う？

教材の小例 · [教材を開く](../algorithms/bipartite-matching.md#drill-bipartite-matching-hopcroft)

**Hopcroft–Karp法**　層を使って複数の増加道を探す。

- 最初の一手　層を使って複数の増加道を探す。
- 確認すること　全頂点から毎回DFSすると密な大入力で遅い。
- 時間　O((V+E)√V)。
- 空間　O(V+E)／O(V+E)

[Hopcroft–Karp法](../algorithms/bipartite-matching.md#hopcroft-karp)（O((V+E)√V)・層を使って複数の増加道を探す）

<a id="note-demo-complexity-total"></a>

## 二重ループの和を数える

教材の小例 · [教材を開く](../algorithms/complexity.md#demo-complexity-total)

**二重ループの総和**　票のグループの長さを合計。

- 最初の一手　票のグループの長さを合計。
- 確認すること　各グループを全件再走査していないか合計する。
- 時間　O(N+M)。
- 空間　O(N+M)／O(N+M)

[二重ループの総和](../algorithms/complexity.md)（O(N+M)・票のグループの長さを合計）

<a id="note-demo-dfs-bfs-advanced-tree"></a>

## 帰りがけのイベントを明示する

教材の小例 · [教材を開く](../algorithms/dfs-bfs-advanced.md#demo-dfs-bfs-advanced-tree)

**木のDFS**　子の終了後に部分木を集計。

- 最初の一手　子の終了後に部分木を集計。
- 確認すること　子の探索が終わる前に部分木サイズを確定しない。
- 時間　O(V+E)。
- 空間　O(N)／O(N)

[木のDFS](../algorithms/dfs-bfs-advanced.md#tree)（O(V+E)・子の終了後に部分木を集計）

<a id="note-demo-dfs-bfs-advanced-cycle"></a>

## 再帰なしの3色DFS

教材の小例 · [教材を開く](../algorithms/dfs-bfs-advanced.md#demo-dfs-bfs-advanced-cycle)

**3色DFS**　探索中へ戻る有向閉路を発見。

- 最初の一手　探索中へ戻る有向閉路を発見。
- 確認すること　探索済みと現在探索中を区別する。自己ループも閉路。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[3色DFS](../algorithms/dfs-bfs-advanced.md#cycle)（O(V+E)・探索中へ戻る有向閉路を発見）

<a id="note-demo-dfs-bfs-advanced-backtracking"></a>

## 経路の印を戻すDFS

教材の小例 · [教材を開く](../algorithms/dfs-bfs-advanced.md#demo-dfs-bfs-advanced-backtracking)

**バックトラッキング**　単純経路を全列挙し印を戻す。

- 最初の一手　単純経路を全列挙し印を戻す。
- 確認すること　別経路のため、帰るときに経路上の印を外す。
- 時間　O(探索木の辺走査総数)。
- 空間　O(V)／O(V+E)

[バックトラッキング](../algorithms/dfs-bfs-advanced.md#backtracking)（O(探索木の辺走査総数)・単純経路を全列挙し印を戻す）

<a id="note-demo-dfs-bfs-advanced-bipartite"></a>

## 全成分を2色に塗る

教材の小例 · [教材を開く](../algorithms/dfs-bfs-advanced.md#demo-dfs-bfs-advanced-bipartite)

**二部グラフ判定**　隣を反対の色で塗る。

- 最初の一手　隣を反対の色で塗る。
- 確認すること　奇数長の閉路は2色に塗れない。全成分を調べる。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[二部グラフ判定](../algorithms/dfs-bfs-advanced.md#bipartite)（O(V+E)・隣を反対の色で塗る）

<a id="note-drill-dfs-bfs-advanced-tree"></a>

## Level 2：頂点1の子に頂点5を追加すると、変わるsizeは？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-advanced.md#drill-dfs-bfs-advanced-tree)

**木のDFS**　子の終了後に部分木を集計。

- 最初の一手　子の終了後に部分木を集計。
- 確認すること　子の探索が終わる前に部分木サイズを確定しない。
- 時間　O(V+E)。
- 空間　O(N)／O(N)

[木のDFS](../algorithms/dfs-bfs-advanced.md#tree)（O(V+E)・子の終了後に部分木を集計）

<a id="note-drill-dfs-bfs-advanced-cycle"></a>

## Level 3：自己ループ1→1と、完了済みの頂点への辺は同じ扱い？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-advanced.md#drill-dfs-bfs-advanced-cycle)

**3色DFS**　探索中へ戻る有向閉路を発見。

- 最初の一手　探索中へ戻る有向閉路を発見。
- 確認すること　探索済みと現在探索中を区別する。自己ループも閉路。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[3色DFS](../algorithms/dfs-bfs-advanced.md#cycle)（O(V+E)・探索中へ戻る有向閉路を発見）

<a id="note-drill-dfs-bfs-advanced-backtracking"></a>

## Level 3：この例でon_pathを最後にFalseへ戻さないと、どこで困る？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-advanced.md#drill-dfs-bfs-advanced-backtracking)

**バックトラッキング**　単純経路を全列挙し印を戻す。

- 最初の一手　単純経路を全列挙し印を戻す。
- 確認すること　別経路のため、帰るときに経路上の印を外す。
- 時間　O(探索木の辺走査総数)。
- 空間　O(V)／O(V+E)

[バックトラッキング](../algorithms/dfs-bfs-advanced.md#backtracking)（O(探索木の辺走査総数)・単純経路を全列挙し印を戻す）

<a id="note-drill-dfs-bfs-advanced-bipartite"></a>

## Level 4：二部グラフの星形K1,3で、全員を2人組にできる？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-advanced.md#drill-dfs-bfs-advanced-bipartite)

**二部グラフ判定**　隣を反対の色で塗る。

- 最初の一手　隣を反対の色で塗る。
- 確認すること　奇数長の閉路は2色に塗れない。全成分を調べる。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[二部グラフ判定](../algorithms/dfs-bfs-advanced.md#bipartite)（O(V+E)・隣を反対の色で塗る）

<a id="note-drill-dfs-bfs-modeling-key-state"></a>

## Level 3：ジャンプを1回だけ使える迷路なら、visitedは何を区別する？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-modeling.md#drill-dfs-bfs-modeling-key-state)

**鍵付き状態BFS**　同じ場所を鍵の有無で分ける。

- 最初の一手　同じ場所を鍵の有無で分ける。
- 確認すること　鍵や残りジャンプの有無も訪問済みのキーに含める。
- 時間　鍵1個 O(HW)。
- 空間　O(HW)／O(HW)

[鍵付き状態BFS](../algorithms/dfs-bfs-states.md#key-state)（鍵1個 O(HW)・同じ場所を鍵の有無で分ける）

<a id="note-model-dfs-bfs-modeling-reachability"></a>

## 例題A：街の道で、始点から目的地へ行けるか

教材の小例 · [教材を開く](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-reachability)

**到達可能性**　始点から最後の頂点へ。

- 最初の一手　始点から最後の頂点へ。
- 確認すること　始点に最初から印を付ける。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[到達可能性](../algorithms/dfs-bfs-patterns.md#reachability)（O(V+E)・始点から最後の頂点へ）

<a id="note-model-dfs-bfs-modeling-grid"></a>

## 例題B：壁のある迷路で最短何回か

教材の小例 · [教材を開く](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-grid)

**グリッド探索**　迷路で壁を避けて移動。

- 最初の一手　迷路で壁を避けて移動。
- 確認すること　上下左右で盤外へ行く前に範囲を確認する。
- 時間　O(HW)。
- 空間　O(HW)／O(HW)

[グリッド探索](../algorithms/dfs-bfs-patterns.md#grid)（O(HW)・迷路で壁を避けて移動）

<a id="note-model-dfs-bfs-modeling-key-state"></a>

## 例題C：鍵を取ると扉を通れる迷路

教材の小例 · [教材を開く](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-key-state)

**鍵付き状態BFS**　同じ場所を鍵の有無で分ける。

- 最初の一手　同じ場所を鍵の有無で分ける。
- 確認すること　鍵や残りジャンプの有無も訪問済みのキーに含める。
- 時間　鍵1個 O(HW)。
- 空間　O(HW)／O(HW)

[鍵付き状態BFS](../algorithms/dfs-bfs-states.md#key-state)（鍵1個 O(HW)・同じ場所を鍵の有無で分ける）

<a id="note-model-dfs-bfs-modeling-matching"></a>

## 例題D：隣り合う空きマスを、重ならずに組にする

教材の小例 · [教材を開く](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-matching)

**二部マッチング**　増加道で組み替える。

- 最初の一手　増加道で組み替える。
- 確認すること　前の探索の印を使い回すと組み替えを見落とす。
- 時間　O(V(E+1))。
- 空間　O(V)／O(V+E)

[二部マッチング](../algorithms/bipartite-matching.md#basic-matching)（O(V(E+1))・増加道で組み替える）

<a id="note-model-dfs-bfs-modeling-virus"></a>

## 例題E：迷路でなくてもBFS — 距離D以内の人へ感染

教材の小例 · [教材を開く](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-virus)

**距離で辺を作る**　感染者の近くの人を調べる。

- 最初の一手　感染者の近くの人を調べる。
- 確認すること　初期感染者から遠い人にも感染が連鎖する。
- 時間　O(N²)。
- 空間　O(N)／O(N)

[距離で辺を作る](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-virus)（O(N²)・感染者の近くの人を調べる）

<a id="note-demo-dfs-bfs-patterns-reachability"></a>

## 始点0からV-1へ行けるか

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-reachability)

**到達可能性**　始点から最後の頂点へ。

- 最初の一手　始点から最後の頂点へ。
- 確認すること　始点に最初から印を付ける。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[到達可能性](../algorithms/dfs-bfs-patterns.md#reachability)（O(V+E)・始点から最後の頂点へ）

<a id="note-demo-dfs-bfs-patterns-components"></a>

## 全頂点を外側で確認する

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-components)

**連結成分**　未訪問から始める回数。

- 最初の一手　未訪問から始める回数。
- 確認すること　辺のない1頂点も1成分。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[連結成分](../algorithms/dfs-bfs-patterns.md#components)（O(V+E)・未訪問から始める回数）

<a id="note-demo-dfs-bfs-patterns-grid"></a>

## 壁のある座標の到達判定

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-grid)

**グリッド探索**　迷路で壁を避けて移動。

- 最初の一手　迷路で壁を避けて移動。
- 確認すること　上下左右で盤外へ行く前に範囲を確認する。
- 時間　O(HW)。
- 空間　O(HW)／O(HW)

[グリッド探索](../algorithms/dfs-bfs-patterns.md#grid)（O(HW)・迷路で壁を避けて移動）

<a id="note-demo-dfs-bfs-patterns-path"></a>

## 最短経路を1つ復元する

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-path)

**経路復元**　初回発見時の親をたどる。

- 最初の一手　初回発見時の親をたどる。
- 確認すること　始点と終点が同じなら距離0、経路は1頂点。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[経路復元](../algorithms/dfs-bfs-patterns.md#path)（O(V+E)・初回発見時の親をたどる）

<a id="note-demo-dfs-bfs-patterns-multi-source"></a>

## 最寄りの始点からの距離

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#demo-dfs-bfs-patterns-multi-source)

**複数始点BFS**　最寄りの店や火元からの距離。

- 最初の一手　最寄りの店や火元からの距離。
- 確認すること　全始点を距離0にしてから取り出す。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[複数始点BFS](../algorithms/dfs-bfs-patterns.md#multi-source)（O(V+E)・最寄りの店や火元からの距離）

<a id="note-drill-dfs-bfs-patterns-reachability"></a>

## Level 1：V=1、E=0なら、0からV-1への答えは？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-reachability)

**到達可能性**　始点から最後の頂点へ。

- 最初の一手　始点から最後の頂点へ。
- 確認すること　始点に最初から印を付ける。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[到達可能性](../algorithms/dfs-bfs-patterns.md#reachability)（O(V+E)・始点から最後の頂点へ）

<a id="note-drill-dfs-bfs-patterns-components"></a>

## Level 2：全ての頂点が孤立していたら、成分数は？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-components)

**連結成分**　未訪問から始める回数。

- 最初の一手　未訪問から始める回数。
- 確認すること　辺のない1頂点も1成分。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[連結成分](../algorithms/dfs-bfs-patterns.md#components)（O(V+E)・未訪問から始める回数）

<a id="note-drill-dfs-bfs-patterns-grid"></a>

## Level 3：この例で(1,1)も壁になった場合、Gへ行ける？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-grid)

**グリッド探索**　迷路で壁を避けて移動。

- 最初の一手　迷路で壁を避けて移動。
- 確認すること　上下左右で盤外へ行く前に範囲を確認する。
- 時間　O(HW)。
- 空間　O(HW)／O(HW)

[グリッド探索](../algorithms/dfs-bfs-patterns.md#grid)（O(HW)・迷路で壁を避けて移動）

<a id="note-drill-dfs-bfs-patterns-path"></a>

## Level 2：V=1の復元では経路と距離はどうなる？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-path)

**経路復元**　初回発見時の親をたどる。

- 最初の一手　初回発見時の親をたどる。
- 確認すること　始点と終点が同じなら距離0、経路は1頂点。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[経路復元](../algorithms/dfs-bfs-patterns.md#path)（O(V+E)・初回発見時の親をたどる）

<a id="note-drill-dfs-bfs-patterns-multi-source"></a>

## Level 3：始点が0と4ではなく1と3なら、距離一覧は？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-patterns.md#drill-dfs-bfs-patterns-multi-source)

**複数始点BFS**　最寄りの店や火元からの距離。

- 最初の一手　最寄りの店や火元からの距離。
- 確認すること　全始点を距離0にしてから取り出す。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[複数始点BFS](../algorithms/dfs-bfs-patterns.md#multi-source)（O(V+E)・最寄りの店や火元からの距離）

<a id="note-demo-dfs-bfs-states-key-state"></a>

## 鍵を取って同じ位置へ戻る

教材の小例 · [教材を開く](../algorithms/dfs-bfs-states.md#demo-dfs-bfs-states-key-state)

**鍵付き状態BFS**　同じ場所を鍵の有無で分ける。

- 最初の一手　同じ場所を鍵の有無で分ける。
- 確認すること　鍵や残りジャンプの有無も訪問済みのキーに含める。
- 時間　鍵1個 O(HW)。
- 空間　O(HW)／O(HW)

[鍵付き状態BFS](../algorithms/dfs-bfs-states.md#key-state)（鍵1個 O(HW)・同じ場所を鍵の有無で分ける）

<a id="note-demo-dfs-bfs-states-zero-one"></a>

## 距離が改善されたら再登録する

教材の小例 · [教材を開く](../algorithms/dfs-bfs-states.md#demo-dfs-bfs-states-zero-one)

**0-1 BFS**　無料移動を先に処理。

- 最初の一手　無料移動を先に処理。
- 確認すること　最初の発見後も距離が縮む。等しい時の再登録は不要。
- 時間　O(V+E)。
- 空間　O(V+E)／O(V+E)

[0-1 BFS](../algorithms/dfs-bfs-states.md#zero-one)（O(V+E)・無料移動を先に処理）

<a id="note-demo-dfs-bfs-states-direction"></a>

## 向きまで持つ0-1 BFS

教材の小例 · [教材を開く](../algorithms/dfs-bfs-states.md#demo-dfs-bfs-states-direction)

**方向つき探索**　曲がる回数を最小にする。

- 最初の一手　曲がる回数を最小にする。
- 確認すること　同じ座標でも向きで次に払う費用が変わる。
- 時間　O(HW)。
- 空間　O(HW)／O(HW)

[方向つき探索](../algorithms/dfs-bfs-states.md#direction-state)（O(HW)・曲がる回数を最小にする）

<a id="note-drill-dfs-bfs-states-key-state"></a>

## Level 3：distをH×Wへ戻すと、この入力で何を見落とす？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-states.md#drill-dfs-bfs-states-key-state)

**鍵付き状態BFS**　同じ場所を鍵の有無で分ける。

- 最初の一手　同じ場所を鍵の有無で分ける。
- 確認すること　鍵や残りジャンプの有無も訪問済みのキーに含める。
- 時間　鍵1個 O(HW)。
- 空間　O(HW)／O(HW)

[鍵付き状態BFS](../algorithms/dfs-bfs-states.md#key-state)（鍵1個 O(HW)・同じ場所を鍵の有無で分ける）

<a id="note-drill-dfs-bfs-states-zero-one"></a>

## Level 4：同じ距離への遷移も全て再登録すると何が起きる？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-states.md#drill-dfs-bfs-states-zero-one)

**0-1 BFS**　無料移動を先に処理。

- 最初の一手　無料移動を先に処理。
- 確認すること　最初の発見後も距離が縮む。等しい時の再登録は不要。
- 時間　O(V+E)。
- 空間　O(V+E)／O(V+E)

[0-1 BFS](../algorithms/dfs-bfs-states.md#zero-one)（O(V+E)・無料移動を先に処理）

<a id="note-drill-dfs-bfs-states-direction"></a>

## Level 4：1行のS..Gで方向変更回数は何回？歩数とは同じ？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-states.md#drill-dfs-bfs-states-direction)

**方向つき探索**　曲がる回数を最小にする。

- 最初の一手　曲がる回数を最小にする。
- 確認すること　同じ座標でも向きで次に払う費用が変わる。
- 時間　O(HW)。
- 空間　O(HW)／O(HW)

[方向つき探索](../algorithms/dfs-bfs-states.md#direction-state)（O(HW)・曲がる回数を最小にする）

<a id="note-drill-dfs-bfs-transformations-key-state"></a>

## Level 3：鍵付きBFSに経路復元を追加すると、prevの次元と値は何にする？

教材の小例 · [教材を開く](../algorithms/dfs-bfs-transformations.md#drill-dfs-bfs-transformations-key-state)

**鍵付き状態BFS**　同じ場所を鍵の有無で分ける。

- 最初の一手　同じ場所を鍵の有無で分ける。
- 確認すること　鍵や残りジャンプの有無も訪問済みのキーに含める。
- 時間　鍵1個 O(HW)。
- 空間　O(HW)／O(HW)

[鍵付き状態BFS](../algorithms/dfs-bfs-states.md#key-state)（鍵1個 O(HW)・同じ場所を鍵の有無で分ける）

<a id="note-demo-dynamic-programming-dp"></a>

## フィボナッチ数列

教材の小例 · [教材を開く](../algorithms/dynamic-programming.md#demo-dynamic-programming-dp)

**動的計画法・フィボナッチ**　隣り合う2項から次を作る。

- 最初の一手　隣り合う2項から次を作る。
- 確認すること　0番目を求める入力で1番目の領域を忘れない。
- 時間　O(N)。
- 空間　O(N)／O(N)

[動的計画法・フィボナッチ](../algorithms/dynamic-programming.md)（O(N)・隣り合う2項から次を作る）

<a id="note-demo-graph-patterns-kahn"></a>

## 依存順を求める

教材の小例 · [教材を開く](../algorithms/graph-patterns.md#demo-graph-patterns-kahn)

**トポロジカルソート**　入次数0から依存順に処理。

- 最初の一手　入次数0から依存順に処理。
- 確認すること　取り出せた数がV未満なら有向閉路がある。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[トポロジカルソート](../algorithms/graph-patterns.md#kahn)（O(V+E)・入次数0から依存順に処理）

<a id="note-demo-graph-patterns-floyd"></a>

## 全頂点対の距離

教材の小例 · [教材を開く](../algorithms/graph-patterns.md#demo-graph-patterns-floyd)

**Warshall–Floyd**　中継点を順に解禁する全点対距離。

- 最初の一手　中継点を順に解禁する全点対距離。
- 確認すること　経由点のループが最も外側。
- 時間　O(V³)。
- 空間　O(V²)／O(V²+E)

[Warshall–Floyd](../algorithms/graph-patterns.md#floyd)（O(V³)・中継点を順に解禁する全点対距離）

<a id="note-demo-segment-tree-segment"></a>

## 1点代入と区間最小値

教材の小例 · [教材を開く](../algorithms/segment-tree.md#demo-segment-tree-segment)

**セグメント木**　1点変更と区間最小値。

- 最初の一手　1点変更と区間最小値。
- 確認すること　空区間の結果を演算の単位元にする。
- 時間　O(N+Q log N)。
- 空間　O(N)／O(N)

[セグメント木](../algorithms/segment-tree.md)（構築 O(N)・各 O(log N)・1点変更と区間最小値）

<a id="note-demo-sorting-sort"></a>

## 複数条件をタプルにする

教材の小例 · [教材を開く](../algorithms/sorting.md#demo-sorting-sort)

**ソート**　複数条件の順位をタプルで表す。

- 最初の一手　複数条件の順位をタプルで表す。
- 確認すること　全体を降順にすると同点時の番号まで逆になる。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[ソート](../algorithms/sorting.md)（O(N log N)・複数条件の順位をタプルで表す）

<a id="note-demo-string-patterns-rle"></a>

## 同じ文字の連続をまとめる

教材の小例 · [教材を開く](../algorithms/string-patterns.md#demo-string-patterns-rle)

**ランレングス圧縮**　同じ文字の連続を数える。

- 最初の一手　同じ文字の連続を数える。
- 確認すること　文字が変わらないまま終わった最後の連続部分も記録する。
- 時間　O(N)。
- 空間　O(N)／O(N)

[ランレングス圧縮](../algorithms/string-patterns.md#rle)（O(N)・同じ文字の連続を数える）

<a id="note-demo-string-patterns-z"></a>

## パターンの全出現位置

教材の小例 · [教材を開く](../algorithms/string-patterns.md#demo-string-patterns-z)

**Z-algorithm**　パターンの全出現位置。

- 最初の一手　パターンの全出現位置。
- 確認すること　区切りが元の文字列内にも出ると境界をまたいでしまう。
- 時間　O(N+M)。
- 空間　O(N+M)／O(N+M)

[Z-algorithm](../algorithms/string-patterns.md#z)（O(N+M)・パターンの全出現位置）

<a id="note-demo-tree-and-doubling-doubling"></a>

## K回後の移動先

教材の小例 · [教材を開く](../algorithms/tree-and-doubling.md#demo-tree-and-doubling-doubling)

**ダブリング**　K回後の移動先。

- 最初の一手　K回後の移動先。
- 確認すること　K=0 なら移動しない。最大Kから表の段数を決める。
- 時間　準備 O(N log(K+2))。
- 空間　O(N log(K+2))／O(N log(K+2))

[ダブリング](../algorithms/tree-and-doubling.md#doubling)（準備 O(N log(K+2))・K回後の移動先）

<a id="note-demo-tree-and-doubling-lca"></a>

## 木の距離問い合わせ

教材の小例 · [教材を開く](../algorithms/tree-and-doubling.md#demo-tree-and-doubling-lca)

**最小共通祖先**　木の距離を共通祖先で計算。

- 最初の一手　木の距離を共通祖先で計算。
- 確認すること　深さをそろえてから祖先を比較する。両端が同一なら距離0。
- 時間　O((N+Q) log N)。
- 空間　O(N log N)／O(N log N)

[最小共通祖先](../algorithms/tree-and-doubling.md#method-lca)（準備 O(N log N)・各 O(log N)・木の距離を共通祖先で計算）

<a id="note-demo-union-find-dsu"></a>

## 標準DSUと連結成分数

教材の小例 · [教材を開く](../algorithms/union-find.md#demo-union-find-dsu)

**Union-Find**　根を結合し成分を数える。

- 最初の一手　根を結合し成分を数える。
- 確認すること　同じ根を再び結んでも成分数は減らない。
- 時間　O((N+M) α(N))。
- 空間　O(N)／O(N)

[Union-Find](../algorithms/union-find.md)（各償却 O(α(N))・根を結合し成分を数える）

<a id="note-demo-01-sorting-sort"></a>

## 昇順・降順・安定な複数キー

教材の小例 · [教材を開く](../learning-notes/01_sorting.md#demo-01-sorting-sort)

**ソート**　複数条件の順位をタプルで表す。

- 最初の一手　複数条件の順位をタプルで表す。
- 確認すること　全体を降順にすると同点時の番号まで逆になる。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[ソート](../algorithms/sorting.md)（O(N log N)・複数条件の順位をタプルで表す）

<a id="note-demo-01-sorting-merge-sort"></a>

## マージソート

教材の小例 · [教材を開く](../learning-notes/01_sorting.md#demo-01-sorting-merge-sort)

**マージソート**　半分ずつ整列し併合。

- 最初の一手　半分ずつ整列し併合。
- 確認すること　同値で左を優先すると安定性を保てる。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[マージソート](../learning-notes/01_sorting.md#merge-sort)（O(N log N)・半分ずつ整列し併合）

<a id="note-demo-01-sorting-compression"></a>

## 座標圧縮

教材の小例 · [教材を開く](../learning-notes/01_sorting.md#demo-01-sorting-compression)

**座標圧縮**　巨大な座標を順位へ変換。

- 最初の一手　巨大な座標を順位へ変換。
- 確認すること　同値は同順位。元の距離は保存されない。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[座標圧縮](../techniques/coordinate-compression.md)（O(N log N)・巨大な座標を順位へ変換）

<a id="note-demo-02-binary-search-binary"></a>

## bisectで範囲と個数を調べる

教材の小例 · [教材を開く](../learning-notes/02_binary_search.md#demo-02-binary-search-binary)

**二分探索**　昇順配列の境界4パターン。

- 最初の一手　昇順配列の境界4パターン。
- 確認すること　検索前に整列。末尾の挿入位置を参照しない。
- 時間　O(N log N)（整列込み）。
- 空間　O(N)／O(N)

[二分探索](../learning-notes/02_binary_search.md)（各 O(log N)・昇順配列の境界4パターン）

<a id="note-demo-02-binary-search-answer-search"></a>

## 答えを二分探索する

教材の小例 · [教材を開く](../learning-notes/02_binary_search.md#demo-02-binary-search-answer-search)

**答えの二分探索**　最大の可否を判定する。

- 最初の一手　最大の可否を判定する。
- 確認すること　真と偽が何度も切り替わると使えない。
- 時間　O(log U) 回の判定。
- 空間　O(1)／O(1)

[答えの二分探索](../learning-notes/basics.md#answer)（O(log U) 回の判定・最大の可否を判定する）

<a id="note-demo-02-binary-search-nearest"></a>

## ソート＋二分探索：最も近い値

教材の小例 · [教材を開く](../learning-notes/02_binary_search.md#demo-02-binary-search-nearest)

**最も近い値**　挿入位置の前と後を比べる。

- 最初の一手　挿入位置の前と後を比べる。
- 確認すること　境界0と末尾では左右の片方しか使えない。
- 時間　O(N log N+Q log N)。
- 空間　O(N)／O(N)

[最も近い値](../learning-notes/02_binary_search.md#demo-02-binary-search-nearest)（O(N log N+Q log N)・挿入位置の前と後を比べる）

<a id="note-demo-02-binary-search-budget"></a>

## 累積和＋二分探索：予算内の最大個数

教材の小例 · [教材を開く](../learning-notes/02_binary_search.md#demo-02-binary-search-budget)

**予算内の最大個数**　累積和に対して境界を探す。

- 最初の一手　累積和に対して境界を探す。
- 確認すること　負の費用が混ざると累積和が整列順にならない。
- 時間　O(N+Q log N)。
- 空間　O(N)／O(N)

[予算内の最大個数](../learning-notes/02_binary_search.md#demo-02-binary-search-budget)（O(N+Q log N)・累積和に対して境界を探す）

<a id="note-demo-03-dp-stairs"></a>

## 階段の登り方

教材の小例 · [教材を開く](../learning-notes/03_dp.md#demo-03-dp-stairs)

**階段DP**　最後の一歩で分けて経路を数える。

- 最初の一手　最後の一歩で分けて経路を数える。
- 確認すること　何もしていない開始位置は1通り。
- 時間　O(N)。
- 空間　O(N)／O(N)

[階段DP](../learning-notes/03_dp.md#stairs)（O(N)・最後の一歩で分けて経路を数える）

<a id="note-demo-03-dp-dp-bag"></a>

## 0/1ナップサック

教材の小例 · [教材を開く](../learning-notes/03_dp.md#demo-03-dp-dp-bag)

**ナップサックDP**　最大価値、個数制限による更新方向。

- 最初の一手　最大価値、個数制限による更新方向。
- 確認すること　0/1では容量を降順にし、同じ品を二度使わない。
- 時間　O(NW)。
- 空間　O(W)／O(N+W)

[ナップサックDP](../learning-notes/dp-practice.md#bag)（O(NW)・最大価値、個数制限による更新方向）

<a id="note-demo-03-dp-dp-interval"></a>

## 区間の最小併合費用

教材の小例 · [教材を開く](../learning-notes/03_dp.md#demo-03-dp-dp-interval)

**区間DP**　短い区間から併合費用を求める。

- 最初の一手　短い区間から併合費用を求める。
- 確認すること　短い区間を先に埋め、両端以外を分割位置にする。
- 時間　O(N³)。
- 空間　O(N²)／O(N²)

[区間DP](../learning-notes/03_dp.md#interval-dp)（O(N³)・短い区間から併合費用を求める）

<a id="note-demo-03-dp-lis"></a>

## LISの長さ

教材の小例 · [教材を開く](../learning-notes/03_dp.md#demo-03-dp-lis)

**最長増加部分列**　長さごとの末尾最小値。

- 最初の一手　長さごとの末尾最小値。
- 確認すること　狭義増加と広義増加で同値を置く側が違う。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[最長増加部分列](../learning-notes/03_dp.md#method-lis)（O(N log N)・長さごとの末尾最小値）

<a id="note-demo-04-greedy-greedy"></a>

## 終了時刻順の区間選択

教材の小例 · [教材を開く](../learning-notes/04_greedy.md#demo-04-greedy-greedy)

**区間貪欲・交換法**　半開区間なら接してよい。閉区間の仕事と比較。

- 最初の一手　半開区間なら接してよい。閉区間の仕事と比較。
- 確認すること　半開区間は端の一致が可。閉区間の仕事は不可。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[区間貪欲・交換法](../learning-notes/04_greedy.md)（O(N log N)・半開区間なら接してよい。閉区間の仕事と比較）

<a id="note-demo-05-graph-bfs"></a>

## BFSの距離と、スタックDFSの到達数

教材の小例 · [教材を開く](../learning-notes/05_graph.md#demo-05-graph-bfs)

**BFS・DFSの基本**　キューとスタックを手で追う。

- 最初の一手　キューとスタックを手で追う。
- 確認すること　発見してキューに入れた時点で印を付ける。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う）

<a id="note-demo-05-graph-dfs"></a>

## 再帰DFSの呼び出しと復帰

教材の小例 · [教材を開く](../learning-notes/05_graph.md#demo-05-graph-dfs)

**再帰DFS**　行きと帰りの順番を追う。

- 最初の一手　行きと帰りの順番を追う。
- 確認すること　深い鎖では再帰の深さが頂点数に比例する。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[再帰DFS](../learning-notes/05_graph.md#demo-05-graph-dfs)（O(V+E)・行きと帰りの順番を追う）

<a id="note-demo-05-graph-stack"></a>

## 再帰と同じ順序の反復DFS

教材の小例 · [教材を開く](../learning-notes/05_graph.md#demo-05-graph-stack)

**反復DFS**　再帰と同じ順序を再現。

- 最初の一手　再帰と同じ順序を再現。
- 確認すること　再帰と同じ列を得るには次に調べる辺も持つ。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[反復DFS](../learning-notes/05_graph.md#demo-05-graph-stack)（O(V+E)・再帰と同じ順序を再現）

<a id="note-demo-05-graph-dijkstra"></a>

## 非負重みの最短距離

教材の小例 · [教材を開く](../learning-notes/05_graph.md#demo-05-graph-dijkstra)

**Dijkstra法**　非負重みの単純グラフで最短距離。

- 最初の一手　非負重みの単純グラフで最短距離。
- 確認すること　負辺があると最小の仮距離を確定できない。
- 時間　O((V+E) log V)。
- 空間　O(V+E)／O(V+E)

[Dijkstra法](../learning-notes/05_graph.md#method-dijkstra)（O((V+E) log V)・非負重みの単純グラフで最短距離）

<a id="note-drill-05-graph-bfs"></a>

## Level 1：基礎例のBFSで、0の隣接先を3,1の順に変えると距離は変わる？

教材の小例 · [教材を開く](../learning-notes/05_graph.md#drill-05-graph-bfs)

**BFS・DFSの基本**　キューとスタックを手で追う。

- 最初の一手　キューとスタックを手で追う。
- 確認すること　発見してキューに入れた時点で印を付ける。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う）

<a id="note-drill-05-graph-dfs"></a>

## Level 2：再帰DFSのenterとexitを手で列挙する。なぜexit 0が最後？

教材の小例 · [教材を開く](../learning-notes/05_graph.md#drill-05-graph-dfs)

**再帰DFS**　行きと帰りの順番を追う。

- 最初の一手　行きと帰りの順番を追う。
- 確認すること　深い鎖では再帰の深さが頂点数に比例する。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[再帰DFS](../learning-notes/05_graph.md#demo-05-graph-dfs)（O(V+E)・行きと帰りの順番を追う）

<a id="note-drill-05-graph-path"></a>

## Level 3：距離だけでなく実際の経路が欲しくなったら、何を1つ追加する？

教材の小例 · [教材を開く](../learning-notes/05_graph.md#drill-05-graph-path)

**経路復元**　初回発見時の親をたどる。

- 最初の一手　初回発見時の親をたどる。
- 確認すること　始点と終点が同じなら距離0、経路は1頂点。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[経路復元](../algorithms/dfs-bfs-patterns.md#path)（O(V+E)・初回発見時の親をたどる）

<a id="note-demo-06-data-structures-structures"></a>

## 頻度集計と上位の値

教材の小例 · [教材を開く](../learning-notes/06_data_structures.md#demo-06-data-structures-structures)

**データ構造**　繰り返す操作から選ぶ。

- 最初の一手　繰り返す操作から選ぶ。
- 確認すること　異なる値の数と総要素数を区別する。
- 時間　平均 O(N)。
- 空間　O(N)／O(N)

[データ構造](../learning-notes/06_data_structures.md)（辞書 平均 O(1)・ヒープ O(log N)・繰り返す操作から選ぶ）

<a id="note-demo-06-data-structures-dsu"></a>

## Union-Findによる連結判定

教材の小例 · [教材を開く](../learning-notes/06_data_structures.md#demo-06-data-structures-dsu)

**Union-Find**　根を結合し成分を数える。

- 最初の一手　根を結合し成分を数える。
- 確認すること　同じ根を再び結んでも成分数は減らない。
- 時間　O(N+Q α(N))。
- 空間　O(N)／O(N)

[Union-Find](../algorithms/union-find.md)（各償却 O(α(N))・根を結合し成分を数える）

<a id="note-demo-06-data-structures-fenwick"></a>

## 1点加算と区間和

教材の小例 · [教材を開く](../learning-notes/06_data_structures.md#demo-06-data-structures-fenwick)

**Fenwick木**　1点加算と区間和。

- 最初の一手　1点加算と区間和。
- 確認すること　外部の0番を内部の1番へずらす。
- 時間　O(N+Q log N)。
- 空間　O(N)／O(N)

[Fenwick木](../learning-notes/06_data_structures.md#method-fenwick)（各 O(log N)・1点加算と区間和）

<a id="note-demo-07-math-math"></a>

## GCD・LCM・素因数分解

教材の小例 · [教材を開く](../learning-notes/07_math.md#demo-07-math-math)

**整数数学**　素因数・合同式・組合せ。

- 最初の一手　素因数・合同式・組合せ。
- 確認すること　1の素因数は空。最後に残った素数を落とさない。
- 時間　O(√a+log min(a,b))。
- 空間　O(log a)／O(log a)

[整数数学](../learning-notes/07_math.md)（試し割り O(√N)・篩 O(N log log N)・素因数・合同式・組合せ）

<a id="note-demo-07-math-sieve"></a>

## 篩と組合せの前計算

教材の小例 · [教材を開く](../learning-notes/07_math.md#demo-07-math-sieve)

**素数表と組合せ**　篩と合同式を前計算。

- 最初の一手　篩と合同式を前計算。
- 確認すること　0と1は素数でない。階乗を逆元にする範囲に注意。
- 時間　O(N log log(N+2)+log p)。
- 空間　O(N)／O(N)

[素数表と組合せ](../learning-notes/07_math.md#demo-07-math-sieve)（篩 O(N log log N)・階乗 O(N)・篩と合同式を前計算）

<a id="note-demo-08-bit-bit"></a>

## 部分集合和のbit全探索

教材の小例 · [教材を開く](../learning-notes/08_bit.md#demo-08-bit-bit)

**bit全探索**　部分集合と部分集合和。

- 最初の一手　部分集合と部分集合和。
- 確認すること　空集合を飛ばさない。負数があると途中で打ち切れない。
- 時間　O(N·2^N)。
- 空間　O(1)／O(N)

[bit全探索](../learning-notes/08_bit.md)（O(N·2^N)・部分集合と部分集合和）

<a id="note-demo-08-bit-submask"></a>

## 指定した集合の全部分集合

教材の小例 · [教材を開く](../learning-notes/08_bit.md#demo-08-bit-submask)

**部分集合の列挙**　立ったKビットからさらに選ぶ。

- 最初の一手　立ったKビットからさらに選ぶ。
- 確認すること　0を出力してから止める。続けると元の集合に戻る。
- 時間　O(2^K) 回の更新。
- 空間　O(1)／O(1)

[部分集合の列挙](../learning-notes/08_bit.md#demo-08-bit-submask)（O(2^K) 回の更新・立ったKビットからさらに選ぶ）

<a id="note-demo-09-complexity-prefix"></a>

## 累積和の区間問い合わせ

教材の小例 · [教材を開く](../learning-notes/09_complexity.md#demo-09-complexity-prefix)

**累積和**　左端までの合計を引く。

- 最初の一手　左端までの合計を引く。
- 確認すること　先頭の0を用意し、半開区間の右端から左端を引く。
- 時間　O(N+Q)。
- 空間　O(N)／O(N)

[累積和](../techniques/prefix-sums-and-imos.md#prefix)（O(N+Q)・左端までの合計を引く）

<a id="note-demo-09-complexity-window"></a>

## 非負数列の最長区間

教材の小例 · [教材を開く](../learning-notes/09_complexity.md#demo-09-complexity-window)

**連続区間の条件**　負数で和の単調性が崩れる。

- 最初の一手　負数で和の単調性が崩れる。
- 確認すること　負数で和が戻ると右端を進めるだけでは足りない。
- 時間　O(N)。
- 空間　O(1)／O(N)

[連続区間の条件](../learning-notes/basics.md#window)（O(N²) → O(N)・負数で和の単調性が崩れる）

<a id="note-drill-graph-search-roadmap-bfs"></a>

## Level 1：0–1–2と0–3のグラフを始点0から探索する。BFSのキューとDFSのスタックを各操作後に書く。

教材の小例 · [教材を開く](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-bfs)

**BFS・DFSの基本**　キューとスタックを手で追う。

- 最初の一手　キューとスタックを手で追う。
- 確認すること　発見してキューに入れた時点で印を付ける。
- 時間　O(V+E)。
- 空間　O(V)／O(V+E)

[BFS・DFSの基本](../learning-notes/05_graph.md)（O(V+E)・キューとスタックを手で追う）

<a id="note-drill-graph-search-roadmap-grid"></a>

## Level 2：盤面「..# / #.# / #..」の空きマスのグループ数を求める。

教材の小例 · [教材を開く](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-grid)

**グリッド探索**　迷路で壁を避けて移動。

- 最初の一手　迷路で壁を避けて移動。
- 確認すること　上下左右で盤外へ行く前に範囲を確認する。
- 時間　O(HW)。
- 空間　O(HW)／O(HW)

[グリッド探索](../algorithms/dfs-bfs-patterns.md#grid)（O(HW)・迷路で壁を避けて移動）

<a id="note-drill-graph-search-roadmap-key-state"></a>

## Level 3：盤面a.SAGで、SからGへの最短歩数を求める。鍵aを取るまで扉Aを通れない。

教材の小例 · [教材を開く](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-key-state)

**鍵付き状態BFS**　同じ場所を鍵の有無で分ける。

- 最初の一手　同じ場所を鍵の有無で分ける。
- 確認すること　鍵や残りジャンプの有無も訪問済みのキーに含める。
- 時間　鍵1個 O(HW)。
- 空間　O(HW)／O(HW)

[鍵付き状態BFS](../algorithms/dfs-bfs-states.md#key-state)（鍵1個 O(HW)・同じ場所を鍵の有無で分ける）

<a id="note-drill-graph-search-roadmap-matching"></a>

## Level 4：左0は右0,1を選べる。左1は右0だけを選べる。左0→右0を先に決めた後で最大何組にできる？

教材の小例 · [教材を開く](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-matching)

**二部マッチング**　増加道で組み替える。

- 最初の一手　増加道で組み替える。
- 確認すること　前の探索の印を使い回すと組み替えを見落とす。
- 時間　O(V(E+1))。
- 空間　O(V)／O(V+E)

[二部マッチング](../algorithms/bipartite-matching.md#basic-matching)（O(V(E+1))・増加道で組み替える）

<a id="note-drill-graph-search-roadmap-direction"></a>

## Level 5：同じ迷路で、(a)歩数最小、(b)曲がる回数最小、(c)隣接空きマスの重複なしペア数最大を別々に求める。どの状態・手法を選ぶ？

教材の小例 · [教材を開く](../learning-notes/graph-search-roadmap.md#drill-graph-search-roadmap-direction)

**方向つき探索**　曲がる回数を最小にする。

- 最初の一手　曲がる回数を最小にする。
- 確認すること　同じ座標でも向きで次に払う費用が変わる。
- 時間　歩数・方向 O(HW)、割当 O(HW√(HW))。
- 空間　O(HW)／O(HW)

[方向つき探索](../algorithms/dfs-bfs-states.md#direction-state)（O(HW)・曲がる回数を最小にする）

<a id="note-demo-coordinate-compression-compression"></a>

## 圧縮・復元・圧縮後の頻度

教材の小例 · [教材を開く](../techniques/coordinate-compression.md#demo-coordinate-compression-compression)

**座標圧縮**　巨大な座標を順位へ変換。

- 最初の一手　巨大な座標を順位へ変換。
- 確認すること　同値は同順位。元の距離は保存されない。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[座標圧縮](../techniques/coordinate-compression.md)（O(N log N)・巨大な座標を順位へ変換）

<a id="note-demo-hash-maps-and-sets-hash"></a>

## 同じ値を選ぶ2要素の組数

教材の小例 · [教材を開く](../techniques/hash-maps-and-sets.md#demo-hash-maps-and-sets-hash)

**連想配列と集合**　同じ値を選ぶ2要素の組数。

- 最初の一手　同じ値を選ぶ2要素の組数。
- 確認すること　同じ人を2回選ばず、左右を入れ替えた組も重ねない。
- 時間　平均 O(N)。
- 空間　O(N)／O(N)

[連想配列と集合](../techniques/hash-maps-and-sets.md)（平均 O(N)・同じ値を選ぶ2要素の組数）

<a id="note-demo-hash-maps-and-sets-positions"></a>

## 区間内の指定値の個数

教材の小例 · [教材を開く](../techniques/hash-maps-and-sets.md#demo-hash-maps-and-sets-positions)

**出現位置の逆引き**　区間内の指定値の個数。

- 最初の一手　区間内の指定値の個数。
- 確認すること　右端を含むかで使う境界を変える。
- 時間　平均 O(N+Q log N)。
- 空間　O(N)／O(N)

[出現位置の逆引き](../techniques/hash-maps-and-sets.md#positions)（平均 O(N+Q log N)・区間内の指定値の個数）

<a id="note-demo-interval-merging-merging"></a>

## 和集合の区間と長さ

教材の小例 · [教材を開く](../techniques/interval-merging.md#demo-interval-merging-merging)

**区間マージ**　予約の和集合と被覆長。

- 最初の一手　予約の和集合と被覆長。
- 確認すること　包含される短い区間で右端を縮めない。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[区間マージ](../techniques/interval-merging.md)（O(N log N)・予約の和集合と被覆長）

<a id="note-demo-partial-updates-partial"></a>

## 独立ケースの更新と復元の例

教材の小例 · [教材を開く](../techniques/partial-updates.md#demo-partial-updates-partial)

**差分更新と復元**　票の変更先だけを比較する。

- 最初の一手　票の変更先だけを比較する。
- 確認すること　減る候補があると変更先だけで最大を決められない。
- 時間　O(N+K)。
- 空間　O(N+K)／O(N+K)

[差分更新と復元](../techniques/partial-updates.md)（O(N+M)（選挙）・票の変更先だけを比較する）

<a id="note-demo-prefix-sums-and-imos-prefix"></a>

## 1次元累積和：区間和を引き算にする

教材の小例 · [教材を開く](../techniques/prefix-sums-and-imos.md#demo-prefix-sums-and-imos-prefix)

**累積和**　左端までの合計を引く。

- 最初の一手　左端までの合計を引く。
- 確認すること　先頭の0を用意し、半開区間の右端から左端を引く。
- 時間　O(N+Q)。
- 空間　O(N)／O(N)

[累積和](../techniques/prefix-sums-and-imos.md#prefix)（O(N+Q)・左端までの合計を引く）

<a id="note-demo-prefix-sums-and-imos-imos"></a>

## 区間加算の一括処理

教材の小例 · [教材を開く](../techniques/prefix-sums-and-imos.md#demo-prefix-sums-and-imos-imos)

**いもす法**　区間加算を両端の更新へ。

- 最初の一手　区間加算を両端の更新へ。
- 確認すること　右端Nで引くために末尾にも領域を取る。
- 時間　O(N+Q)。
- 空間　O(N)／O(N)

[いもす法](../techniques/prefix-sums-and-imos.md#imos)（O(N+Q)・区間加算を両端の更新へ）

<a id="note-demo-prefix-sums-and-imos-rectangle"></a>

## 長方形の和

教材の小例 · [教材を開く](../techniques/prefix-sums-and-imos.md#demo-prefix-sums-and-imos-rectangle)

**2次元累積和**　長方形を4隅で計算。

- 最初の一手　長方形を4隅で計算。
- 確認すること　二重に引いた左上を足し戻す。
- 時間　O(HW+Q)。
- 空間　O(HW)／O(HW)

[2次元累積和](../techniques/prefix-sums-and-imos.md#rectangle)（O(HW+Q)・長方形を4隅で計算）

<a id="note-demo-sliding-window-and-counting-sliding"></a>

## 重複しない最長連続区間

教材の小例 · [教材を開く](../techniques/sliding-window-and-counting.md#demo-sliding-window-and-counting-sliding)

**しゃくとり法**　重複しない最長の連続区間。

- 最初の一手　重複しない最長の連続区間。
- 確認すること　左から外した要素の出現数を減らす。
- 時間　平均 O(N)。
- 空間　O(N)／O(N)

[しゃくとり法](../techniques/sliding-window-and-counting.md)（平均 O(N)・重複しない最長の連続区間）

<a id="note-demo-sliding-window-and-counting-sum-k"></a>

## 和がKの非空連続区間数

教材の小例 · [教材を開く](../techniques/sliding-window-and-counting.md#demo-sliding-window-and-counting-sum-k)

**和がKの連続区間数**　負数があっても過去の累積和を探せる。

- 最初の一手　負数があっても過去の累積和を探せる。
- 確認すること　K=0で空区間を数えないよう現在値の登録は照会後。
- 時間　平均 O(N)。
- 空間　O(N)／O(N)

[和がKの連続区間数](../techniques/sliding-window-and-counting.md#sum-k)（平均 O(N)・負数があっても過去の累積和を探せる）

<a id="note-demo-subsequence-counting-subsequence"></a>

## 目標Pを部分列として選ぶ方法数

教材の小例 · [教材を開く](../techniques/subsequence-counting.md#demo-subsequence-counting-subsequence)

**部分列の数え上げ**　目標M文字を後ろから更新。

- 最初の一手　目標M文字を後ろから更新。
- 確認すること　同じ文字の二重使用を防ぐため目標側を逆順に回す。
- 時間　O(NM)。
- 空間　O(M)／O(N+M)

[部分列の数え上げ](../techniques/subsequence-counting.md)（O(NM)・目標M文字を後ろから更新）

<a id="note-demo-tie-breaking-tie"></a>

## 実行可能な境界テスト

教材の小例 · [教材を開く](../techniques/tie-breaking.md#demo-tie-breaking-tie)

**同点処理**　同票なら小さい番号を優先。

- 最初の一手　同票なら小さい番号を優先。
- 確認すること　全員同点の場合にどの番号を出すか決める。
- 時間　O(N log N)。
- 空間　O(N)／O(N)

[同点処理](../techniques/tie-breaking.md)（数値2項の比較 O(1)・同票なら小さい番号を優先）

<a id="note-demo-top-two-values-top-two"></a>

## 1回の走査で求める

教材の小例 · [教材を開く](../techniques/top-two-values.md#demo-top-two-values-top-two)

**上位2要素**　最大を除くときの次点を持つ。

- 最初の一手　最大を除くときの次点を持つ。
- 確認すること　同じ最大値の別の人も次点になり得る。
- 時間　O(N)。
- 空間　O(1)／O(N)

[上位2要素](../techniques/top-two-values.md)（O(N)・最大を除くときの次点を持つ）
