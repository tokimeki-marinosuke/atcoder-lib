# ABC350 C — Sort

[交換操作のテンプレートを選ぶ](../techniques/swap-sorting.md) · [ABC350 Cにそのまま使えるコード](../techniques/swap-sorting.md#swap-template-c) · [公式問題](https://atcoder.jp/contests/abc350/tasks/abc350_c)

公式の入力は `2 ≤ N ≤ 2×10^5` の1〜Nの順列です。1始まりで `i < j` を満たす交換を高々 `N-1` 回出力します。条件を満たす操作列なら正解なので、公式サンプルと交換順が異なっても構いません。テンプレートB・Cは `O(N)` 時間で最小回数の操作列を出せます。

## 学習記録

1. 最初は `B = sorted(A)` を作って左から比較し、違うところを交換することを考えました。
2. `j = bisect_left(B, A[i])` で分かるのは、現在の `A[i]` の目的地です。位置 `i` に欲しい `B[i]` が現在どこにあるかは、更新中の `A` の位置情報で調べます。また `A[i] = B[i]` と `A[j] = B[j]` は上書きなので、元の値が保たれる保証がありません。例えば `A=[3,1,2]`、`B=[1,2,3]` の両端をその方法で更新すると `[1,1,3]` になります。
3. `pos[A[i]] = i` として値から現在位置を引けるようにしました。`pos[j] = i` と `pos[i] = j` ではキーが添字になってしまいます。交換前に `pos[A[j]] = i` と `pos[A[i]] = j` を実行すると、移動する値と更新先が対応します。
4. 当初は飛び飛びの整数を含む列を想定していました。そのときの辞書＋ソートは、相異なる整数列全般に使える[A](../techniques/swap-sorting.md#swap-template-a)として残しています。1〜Nの順列と分かったら[逆引きリスト](../techniques/swap-sorting.md#swap-template-b)や[巡回置換](../techniques/swap-sorting.md#swap-template-c)が使えます。任意の目標に対する巡回置換は[目的地の逆引き辞書版](../techniques/swap-sorting.md#swap-template-d)を参照してください。

[最小交換回数の証明](../techniques/swap-sorting.md#swap-cycles) · [困りごと索引](../problem-solving-index.md#search-and-choice) · [トップ](../README.md)
