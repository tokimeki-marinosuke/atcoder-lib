# コンテストを振り返る

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

[解説を隠して再演習](../learning-notes/retry.md) · [新しい大会の記入欄](../learning-notes/retry.md#template)

本番と明記したもの以外は問題別の学習記録や解説への案内です。結果の空欄から正誤は判定しません。

<a id="abc489-review"></a>

## ABC489　振り返り（本番）

[ABC489　振り返り](../contests/ABC489.md)　本番での気づき・順位表を見て戻ったCとDの次の一手

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)|全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)|会議中ずっと空いている部屋の数|R=S と L=E を含む。時刻は添字ではない|予約が前で終わるか後で始まるかを1室で判定|
|[ABC489 D　Christmas Wish Exchange](../contests/ABC489-D.md)|全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)|希望どおり交換できる最大人数|希望者がいた4も5が消えると外れる|希望者ゼロの人を1人だけ外す|

<a id="abc487-review"></a>

## ABC487　振り返り（本番）

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[ABC487 B　D/vided by 2](../contests/ABC487-B.md)|逐次加算 O(1)（最大8枚） → 等比数列 O(1)（最大8枚）|満足度が目標以上になる最初の枚数|極限ちょうどは届かない|1枚目で既に足りるか調べる|
|[ABC487 C　Melonpan](../contests/ABC487-C.md)|O(N²)|端から端まで食べる最小マス数|始点を1個目に数える|上下左右の移動で偶奇が反転する|
|[ABC487 E　D//v//sible](../contests/ABC487-E.md)|O(A+B+log(pK))|A の倍数で B の倍数でない K 番目の桁数|共通の倍数を除外する|余りを更新して周期 p を得る|

<a id="abc484-review"></a>

## ABC484　振り返り（個別解説）

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[ABC484 C　Move One Card](../contests/C-Move-One-Card.md)|O(N)|AをBにできるか|中央のずれまで検証|最初と最後の不一致を囲む|

<a id="abc483-review"></a>

## ABC483　振り返り（個別解説）

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[ABC483 C　Second Choice Election](../contests/ABC483-C.md)|O(N+M)|候補ごとの当選者|票を戻し、同票なら小さい番号|第一希望ごとに第二希望をまとめる|

<a id="abc304-review"></a>

## ABC304　振り返り（問題練習）

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[ABC304 C　Virus](../contests/ABC304-C.md)|O(N²)|最後に感染した人の判定|二次感染も処理する|感染者をキューに入れ全員との距離の二乗を比較|

<a id="abc284-review"></a>

## ABC284　振り返り（問題練習）

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[ABC284 C　Count Connected Components](../contests/ABC284-C.md)|DFS/BFS O(N+M) → Union-Find O(N+M α(N))|連結成分の数|parent の生の値と根を混同しない|異なる根を結んだ時だけ成分数を減らす|

<a id="abc240-review"></a>

## ABC240　振り返り（問題練習）

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[ABC240 C　Jumping Takahashi](../contests/ABC240-C.md)|二択の列挙 O(2^N) → 集合で到達位置だけ保持 平均 O(Σ 到達数) → 到達可能性DP O(NX)|ちょうどXに着けるか|内側の更新で前の状態を失わない|段階ごとに次の配列を空にする|

<a id="abc231-review"></a>

## ABC231　振り返り（問題練習）

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[ABC231 C　Counting 2](../contests/ABC231-C.md)|毎回走査 O(NQ) → ソート・二分探索 O((N+Q) log N)|指定値以上の人数|重複を飛ばさない|未満の個数を全体から引く|

<a id="abc213-review"></a>

## ABC213　振り返り（問題練習）

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[ABC213 C　Reorder Cards](../contests/ABC213-C.md)|O(N log N)|残った座標を元の順で出す|同じ行は同順位|行と列を別々に順位に変える|

<a id="paiza-review"></a>

## paiza　振り返り（個別解説）

|問題|時間|主な内容|復習で確認|次に試すこと|
|---|---|---|---|---|
|[paiza B178　温度分布マップ](../contests/paiza-B178.md)|同時更新 O(NM(N+M)) → 多始点BFS O(NM)|各マスの確定温度|0℃を未確定にしない|N行M列で確定時刻ごとに処理|
|[paiza B185　L・O・V・E](../contests/paiza-B185.md)|位置の全探索 O(N⁴) → 部分列DP O(N)|位置の選び方の総数|同じ位置を使い回さない|途中までできた文字数ごとに足す|
|[paiza S082　タイルの敷き詰め](../contests/paiza-S082.md)|O(HW√(HW))|重ならない最大配置|連結だけでは組数は決まらない|H行W列を市松に分ける|
