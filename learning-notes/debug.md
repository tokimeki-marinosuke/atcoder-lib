# WA・TLE・REを直す

[最初のループ](basics.md) · [計算量](cost.md) · [困りごと索引](../problem-solving-index.md#complexity-and-correctness) · [再演習](retry.md)

## 失敗例から最小の入力を作る

|症状|小さな反例と期待値|調べる行・関連例|時間の目安|
|---|---|---|---|
|WA　境界が1違う|予約 [1,3)、会議 [3,4) は空き1|[同値を通過する側](../contests/ABC489-C.md#edges)|各 O(log N)|
|WA　初期状態で終了しない|最初の10で目標5を超えるなら答え1|[判定してから更新](../contests/ABC487-B.md#loop-invariant)|公式範囲で O(1)|
|WA　同じ手で2回進む|1回で2か3。4には行けない|[次の配列を外で交換](dp-practice.md#jump)|O(NX)|
|WA　全行が一緒に変わる|2×2の左上だけを1にする|[二次元の参照共有](../python/lists.md#py-matrix)|作成 O(HW)|
|TLE　毎回全探索|20万×20万は400億|[前処理で何を減らすか](cost.md)|O(NQ) → O((N+Q) log N)|
|TLE　先頭を消し続ける|3個なら後ろの2個、次は1個がずれる|[deque で左端を取る](../python/tools.md#py-deque)|合計 O(N²) → O(N)|
|RE　IndexError|要素1個で添字1は範囲外。−1は末尾|[番号と位置](../python/input.md#py-indexing)|参照 O(1)|
|RE　KeyError|空の辞書で d[1] を読む|[未登録の既定値](../python/dict.md#py-get)|平均 O(1)|

最初に紙で期待値を決める。小入力だけで正しい全探索を作り、同じ入力で2つの答えを比較する。差が出たら要素を1つずつ減らし、まだ違う最短の例を記録する。途中経過は標準エラーへ出し、提出前に消す。[ローカルテストの手順](../README.md#sample-test)も参照。
