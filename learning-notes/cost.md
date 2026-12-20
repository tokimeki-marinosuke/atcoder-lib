# 制約と計算量から探す

[基本形](#query) · [規模の例](#scale) · [計算量一覧](#orders) · [失敗例](debug.md) · [困りごと索引](../problem-solving-index.md#complexity-and-correctness)

**回数が書かれている変数をすべて拾う。** N は要素数、Q は質問数、X は目標値。20万ずつなら NQ は400億。下の欄は演算規模の比較用で、秒数や合否は予測しない。

<div id="cost-calculator"></div>

<a id="query"></a>

## 固定の配列を Q 回調べる

更新なしの比較。空間欄は補助／入力の配列込み。質問を1行ずつ読み、保存する場合はさらに O(Q)。K は種類数、整数演算は通常の桁数を想定する。

|基本形・主な内容|前処理|1回|回数|全体|空間|
|---|---|---|---|---|---|
|[全探索](basics.md#count) 毎回全員に聞く|なし|O(N)|Q|O(NQ)|O(1)／O(N)|
|[頻度辞書](basics.md#frequency) 完全一致|平均 O(N)|平均 O(1)|Q|平均 O(N+Q)|O(K)／O(N)|
|[ソート＋bisect](../contests/ABC489-C.md) 大小で数える|O(N log N)|O(log N)|Q|O((N+Q) log N)|O(N)／O(N)|
|[累積和](basics.md#sum) 添字区間の和|O(N)|O(1)|Q|O(N+Q)|O(N)／O(N)|
|[ソート＋累積和](basics.md#count) 値の範囲の重み|O(N log N)|O(log N)|Q|O((N+Q) log N)|O(N)／O(N)|
|[Fenwick木](06_data_structures.md#method-fenwick) 点加算と区間和|逐次登録 O(N log N)|更新・質問各 O(log N)|合計 Q|O((N+Q) log N)|O(N)／O(N)|

列が最初から座標順ならソートを省ける。[雪の予想D](../contests/predictions/2026-christmas/D.md)は座標順に累積和を作り、両端を検索して差を取る。

- [ABC489 C](../contests/ABC489-C.md) は log₂200,000 ≈ 17.6。1問に2回探索するので約720万回規模の比較と事前ソート。実測値ではない。
- [ABC489 D](../contests/ABC489-D.md) は while の総取り出し回数が最大 N。毎回全員に聞くと O(N²)、1人の希望先だけなら合計 O(N)。
- 「平均」は辞書でハッシュが良好な場合など。「償却」は再確保を含む一連の操作を合計して1回当たりで評価する場合。「最悪」は最も費用のかかる入力を考える場合。

<a id="orders"></a>

## 小さい順に実装を見る

N は行で示した対象の大きさ。空間は実装の中心部分の補助／入力込みで、列を保持する場合。リンク先の練習で同じ処理が一部にだけ現れる場合もある。

|時間|実装と内容|空間|練習する問題・小例|
|---|---|---|---|
|O(1)|[添字参照](../python/input.md#py-indexing) 1か所だけ読む|O(1)／O(N)|[ABC488 A](../catalog/notes.md#abc488-a)|
|O(log N)|[二分探索](../python/bisect.md#py-bisect-right) 1境界|O(1)／O(N)|[ABC231 C](../contests/ABC231-C.md)|
|O(√N)|[試し割り](07_math.md) 整数 N の因数を探す|出力除き O(1)／整数1個|[素数の練習](../catalog/notes.md#abc084-d) は多数なら篩|
|O(N)|[1回の走査](basics.md#maximum) 最大を取る|O(1)／O(N)|[ABC484 B](../catalog/notes.md#abc484-b)|
|O(N log N)|[終了順ソート](04_greedy.md) 空く順に取る|O(N)／O(N)|[仕事の選択](../contests/paiza-scheduling.md)|
|O(N²)|[全ペア](basics.md#pairs) 左右を決める|O(1)／O(N)|[ABC304 C](../contests/ABC304-C.md) の距離判定|
|O(N³)|[区間DP](dp-practice.md#interval) 区間ごとに境界を全探索|O(N²)／O(N²)|[隣接併合](03_dp.md#interval-dp)|
|O(2^N) 個の葉|[二択](../python/tools.md#py-product) を列挙|逐次 O(N)／O(N)|[ABC489 Dの小例](../contests/ABC489-D.md#wish) ではさらに1葉 O(N)|
|O(N!) 通り|[順列](../python/tools.md#py-permutations) で全順序を調べる|逐次 O(N)／O(N)|[カードの例](../contests/C-Move-One-Card.md) は全順列より操作を絞れる|

### 別の変数が動く場合

M は辺や票の数、H,W は行と列、X は目標の整数、Q は質問数。O(NX) が二乗相当なのは X が N と同程度のとき。値域が数値で大きいときに入力個数だけを見ない。

|時間|何を合計するか・実装|空間（補助／入力込み）|問題|
|---|---|---|---|
|O(N+M)|[全グループの長さ](../algorithms/complexity.md)|O(N+M)／O(N+M)|[ABC483 C](../contests/ABC483-C.md)|
|O(HW)|[マスを一度ずつ確定](../algorithms/dfs-bfs-patterns.md#grid)|O(HW)／O(HW)|[paiza B178](../contests/paiza-B178.md)|
|O(NX)|[各段の位置を走査](dp-practice.md#jump)|O(X)／O(N+X)|[ABC240 C](../contests/ABC240-C.md)|
|O(NQ)|[質問ごとに全室を走査](../contests/ABC489-C.md#edges)|O(1)／O(N)|[ABC489 Cの比較用](../contests/ABC489-C.md)|
|O(Q log N)|[整列後の境界取得](../python/bisect.md#py-bisect-left)|O(1)／O(N)|[ABC231 C](../contests/ABC231-C.md) の質問部分|

<a id="scale"></a>

## 数字から候補をたどる

|N|規模の例|最初に確認すること|
|---|---|---|
|20|2²⁰ = 1,048,576|[部分集合](08_bit.md)を全探索するなら1候補の中身も掛ける。2人の組は190組、順序付きは380通り、全順列は約2.43×10¹⁸通り|
|40|2⁴⁰ は約1兆|[半分全列挙](dp-practice.md#scale)なら前後約105万ずつ。和の照合だけでよいか|
|100|100³ は100万|[三重ループ](../algorithms/graph-patterns.md#floyd)の中のコピー、X が10⁹なら別軸を検討|
|2,000|二乗は400万|[全ペア](basics.md#pairs)で済むか。二次元配列の必要性も確認|
|200,000|N log₂N は約352万|[前処理](#query)と質問を分ける。全走査が各回に隠れていないか|

64ビット環境で参照を8バイトとすると、400万枠は参照だけで約32 MB。各行のリストと個々の整数やタプルの実体も必要。生成中のコピー、出力バッファ、再帰スタックも考える。制約時間だけで正否やACは決まらない。
