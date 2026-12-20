# ABC489 C　Meeting Room Reservation

**会議の開始までに予約が終わるか、会議の終了以降に予約が始まれば、その部屋を使える。**

[基本から](#rooms) · [例題](#edges) · [最短の答え](#code) · [計算量](#cost) · [失敗例](#mistakes) · [関連問題](#next) · [本番の記録](ABC489.md) · [解答を隠して再挑戦](../learning-notes/retry.md#c)

<a id="rooms"></a>

## 1室だけで判定する

[公式問題](https://atcoder.jp/contests/abc489/tasks/abc489_c)を要約すると、各部屋に予約が1件ある。会議中に一瞬でも予約と重なる部屋は使えない。各質問は独立で、会議を予約表に追加しない。

入力は `N Q`、続く N 行に予約 `L R`、続く Q 行に会議 `S E`。部屋数 N と質問数 Q はいずれも 1〜200,000。整数時刻で `0 ≤ L < R ≤ 10⁹`、`0 ≤ S < E ≤ 10⁹`。各質問に対し、ずっと空いている部屋の数を1行ずつ出力する。

予約は半開区間 `[L,R)`。時刻 L は含み、R は含まない。会議も `[S,E)`。前なら `R <= S`、後なら `L >= E` で空き。どちらでもないときだけ `L < E and S < R` で重なる。

<a id="edges"></a>

## 例題　会議が [3,5) のとき

|予約|手で確かめる|使えるか|
|---|---|---|
|`[1,3)`|開始ちょうどに空く|○ 前|
|`[2,6)`|会議を丸ごと含む|×|
|`[5,8)`|終了ちょうどに始まる|○ 後|
|`[3,5)`|完全に一致|×|
|`[2,4)`、`[4,8)`|前半または後半が重なる|×|
|`[3,4)`|会議の中に予約が入る|×|

最初の3室なら答えは2。もし両端を含む仕事なら、接点も重なるので前は `R < S`、後は `L > E` になる。

```python
rooms = [(1, 3), (2, 6), (5, 8)]
for s, e in [(3, 5), (2, 4), (1, 8), (8, 9)]:
    print(sum(r <= s or l >= e for l, r in rooms))
```

出力は順に 2, 1, 0, 3。真を1、偽を0として足す。毎回 N 室の同じ端を調べ直している。

<a id="mistakes"></a>

## 試行のどこがずれたか

- `for j in Start` の j は開始**時刻**。`Start = [1,2,5]` の最後の回に `Start[j]` とすると添字5は範囲外。番号も要るなら `enumerate`、元のペアを使うなら分離する前の `rooms` をたどる。
- `L < S or R > S` は、L が S より小さければ左が真。そうでなければ `R > L >= S` で右が真。どの予約も数えてしまう。`[1,100)` と `[3,7)` では会議中ずっと予約済みなのに真になる。開始同士の比較では、いつ空くかは分からない。

## 数えるだけならペアを手放せる

前と後を同時に満たすと `R <= S < E <= L`。これは `L < R` に反する。従って2組の個数を足しても重複しない。前は終了列だけ、後は開始列だけで判定できる。昇順にすると同じ値の塊の左右がそのまま個数になる。

|列|探す境界（0始まり）|数える対象|
|---|---|---|
|終了 `[3,6,8]`|`r = bisect_right(ends, 3) = 1`|3以下は r 個で1室|
|開始 `[1,2,5]`|`l = bisect_left(starts, 5) = 2`|5未満を引く。5以上は N−l で1室|

よって `1 + (3 - 2) = 2`。独立にソートした後の `zip(starts, ends)` は元の予約を復元しない。例えば `(1,9),(2,4)` から `(1,4),(2,9)` ができてしまう。部屋番号が必要ならIDを残す。1室に複数予約があると、同じ部屋を前と後で二度数えたり、別の予約と重なる部屋まで数えたりする。

<a id="code"></a>

## 完成コード

```python
# このコードは以下のリポジトリを使用しています。
# https://github.com/tokimeki-marinosuke/atcoder-lib
from bisect import bisect_left, bisect_right
import sys

input = sys.stdin.readline


def main():
    N, Q = map(int, input().split())
    starts = []
    ends = []
    for _ in range(N):
        L, R = map(int, input().split())
        starts.append(L)
        ends.append(R)
    starts.sort()
    ends.sort()
    for _ in range(Q):
        S, E = map(int, input().split())
        before = bisect_right(ends, S)
        after = N - bisect_left(starts, E)
        print(before + after)


if __name__ == "__main__":
    main()
```

<a id="cost"></a>

## 計算量と境界テスト

|解法|準備|1問 × Q回|全体|補助／入力保持込み|
|---|---|---|---|---|
|全室を調べる（比較用）|O(N)|O(N)|O(NQ)|O(1)／O(N)|
|前と後の個数を足す|O(N log N)|O(log N)|O(N log N + Q log N)|ソート最悪 O(N)／O(N)|

更新はない。質問を保存せず、各回の追加領域は O(1)。最大で400億室の確認が、ソート後は概算で 2 × 200,000 × 18 ≈ 720万回の境界比較になる。

### 入力例 1

```text
3 4
1 3
2 6
5 8
3 5
2 4
1 8
8 9
```

### 出力例 1

```text
2
1
0
3
```

### 入力例 2

```text
3 4
0 1
1 1000000000
0 1
0 1
1 1000000000
0 1000000000
1 1000000000
```

### 出力例 2

```text
1
2
0
2
```

2回目と4回目の答えが同じか確かめる。終了が同じ2室をまとめて通過できるのは right 側。

<a id="next"></a>

## 関連問題　同じ予約でも何が欲しいか

|次に読む|時間|違い|
|---|---|---|
|[bisect の境界](../python/bisect.md#py-bisect-right)|各 O(log N)|値、挿入位置、個数を区別する|
|[自作予想D・雪とサンタ](predictions/2026-christmas/D.md)|O(N log N)|区間内の人数の和には累積和も要る|
|[paiza・仕事の選択](paiza-scheduling.md)|O(N log N)|閉区間で重ならない仕事を最大個数選ぶ|
|[いもす法](../techniques/prefix-sums-and-imos.md)|O(T+N)|長さ T の時間軸に N 件加算し、各時刻の同時数を出す|

[過去問](../catalog/problems.md) · [困りごと索引](../problem-solving-index.md#ranges-and-updates)
