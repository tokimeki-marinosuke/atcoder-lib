# 最初のループから解法を選ぶ

[困りごと索引](../problem-solving-index.md) · [Pythonの書き方](../catalog/python.md) · [計算量](cost.md) · [失敗例](debug.md) · [関連問題](../catalog/problems.md)

まず小さな入力で答えを手で出す。次に同じ作業をどこで繰り返すか探す。コードの `# 変更` が条件を一つ変えたときの書き換え箇所。N は要素数、Q は質問・更新数。

<a id="count"></a>

## 条件を満たすのは何個？

`[5,2,4,2]` の4以下は2,4,2の3個。1回だけなら O(N)、補助 O(1)。

```python
a = [5, 2, 4, 2]
print(sum(v <= 4 for v in a))  # 3
```

「同じ列に Q 回」なら同じ値を何度も比べる。先に並べて O(N log N)、各回 O(log N)。さらに「個数」を「合計」に変えたら、境界の左側の累積和を引く。累積の準備は O(N)、保存 O(N)。

```python
from bisect import bisect_right
from itertools import accumulate

a = sorted([5, 2, 4, 2])
s = list(accumulate(a, initial=0))
for x in [4, 2]:
    r = bisect_right(a, x)  # 変更　ここまでが x 以下
    print(r, s[r])  # 3 8、2 4
```

「元の順で連続」なら整列できない。`[2,9,2]` の2は隣り合っていない。[ABC231 C](../contests/ABC231-C.md) は逆側の人数を数える。

<a id="maximum"></a>

## 一番大きい値は？

`[-3,-2,-2]` の最大は −2。全件1回 O(N)、補助 O(1)。最大を除くたびに同じ残りを調べるなら見直す。

```python
import heapq

a = [-3, -2, -2]
print(max(a))  # -2
h = [-v for v in a]  # 変更　最大を繰り返し取りたい
heapq.heapify(h)
print([-heapq.heappop(h) for _ in range(2)])  # [-2, -2]
```

上位 K 個なら O(N+K log N)、補助 O(N)。追加は O(log N)。任意位置の変更にはそのまま使えない。空列の max は失敗し、初期値0では全て負のときに誤る。同率2人と異なる値2種類も区別する。[同点処理](../techniques/tie-breaking.md)を確認。

<a id="pairs"></a>

## 2人を選ぶ　候補を作ってから絞る

`a=[2,2,3,5], X=5`。異なる添字を順不同で選ぶ全6組のうち答えは2組。二重ループ O(N²)、補助 O(1)。

|添字 (i,j)|0,1|0,2|0,3|1,2|1,3|2,3|
|---|---|---|---|---|---|---|
|和|4|5|7|5|7|8|

```python
a, X = [2, 2, 3, 5], 5
ans = 0
for j in range(len(a)):
    for i in range(j):          # ① i < j だけ列挙
        if a[i] + a[j] == X:   # ② 和を判定
            ans += 1
print(ans)  # 2
```

③ 右の値 v を固定すると必要なのは `X-v` だけ。④ v=3 なら左に2が2個ある。候補を探し直す代わりに⑤先に出た個数を辞書に保存する。

```python
a, X = [2, 2, 3, 5], 5
seen = {}
ans = 0
for v in a:
    ans += seen.get(X-v, 0)          # 変更　過去だけを読む
    seen[v] = seen.get(v, 0) + 1     # 使ってから登録
print(ans)  # 2
```

平均 O(N)、補助 O(K)（K は種類数）。X=4 の答えは1。先に登録すると最初の2が自分を含め1組、次の2で2組、計3組になる。さらに「異なる結果」を数えるなら [代表の選び方](../techniques/count-distinct-left-moves.md)へ。

<a id="frequency"></a>

## 種類ごとに何回？

`[2,1,2]` の2は2回、位置は0と2。各種類を走査すると O(NK)。同じ入力を変えずに比べる。

```python
from collections import Counter, defaultdict

a = [2, 1, 2]
print(sum(x == 2 for x in a))
freq = [0] * 3
d = {}
positions = defaultdict(list)
for i, x in enumerate(a):         # 変更　1周で全種類を集計
    freq[x] += 1
    d[x] = d.get(x, 0) + 1
    positions[x].append(i)
c = Counter(a)
print(freq[2], d[2], c[2], positions[2])  # 2 2 2 [0, 2]
```

非負で最大 U なら頻度配列は O(N+U) 時間・O(U) 空間。`[10**9,1]` は2個でも巨大。辞書・Counter は平均 O(N) 時間・O(K) 空間。位置まで持つと O(N) 空間。[辞書の追加](../python/dict.md#py-dict)を復習。

<a id="sum"></a>

## 区間の合計を何度も聞かれたら？

`[3,5,2]` の添字1から3未満は 5+2=7。毎回区間を走査すると最悪 O(NQ)。スライスにはコピー分の空間も要る。

```python
a = [3, 5, 2]
print(sum(a[1:3]))
s = [0]
for x in a:
    s.append(s[-1] + x)
print(s[3] - s[1])  # 変更　右端までの10から左の3を引く
```

固定列なら O(N+Q)、補助 O(N)。先頭の3を4にすると後ろの累積も全部ずれる。更新もあるなら [Fenwick木](06_data_structures.md#method-fenwick)へ。

<a id="add"></a>

## 区間に加算したい

0が4個。`[1,4)` と `[2,3)` に1を足すと `[0,1,2,1]`。中央を何度も書き換えると最悪 O(NQ)。

```python
from itertools import accumulate

a = [0] * 4
d = [0] * 5
for l, r in [(1, 4), (2, 3)]:
    for i in range(l, r):
        a[i] += 1
    d[l] += 1  # 変更　上の内側ループをこの2行に
    d[r] -= 1
print(a, list(accumulate(d))[:-1])
```

最後に1回の復元なら O(N+Q)、補助 O(N)。毎回全位置を復元したら改善しない。途中の時刻をすぐ聞かれるか確認。[いもす法](../techniques/prefix-sums-and-imos.md#imos)へ。

<a id="window"></a>

## 条件を満たす連続区間の最長は？

`[2,1,3]` の和が3以下なら最長は先頭2個。左端ごとに右端を伸ばし直す O(N²) から、左右が戻らない O(N) へ。補助は各 O(1)。

```python
a = [2, 1, 3]
best = 0
for l in range(len(a)):
    total = 0
    for r in range(l, len(a)):
        total += a[r]
        if total <= 3:
            best = max(best, r-l+1)
print(best)
l = total = best = 0
for r, v in enumerate(a):  # 変更　右端を一度だけ進める
    total += v
    while total > 3:
        total -= a[l]
        l += 1
    best = max(best, r-l+1)
print(best)
```

非負なら右に足しても和は減らない。`[4,-2]` は一度4で超えるが長さ2で復活する。負数を含み「和がちょうど K の個数」なら [累積和と辞書](../techniques/sliding-window-and-counting.md#sum-k)へ。

<a id="interval"></a>

## 予約は重なる？

会議 `[3,5)` と予約 `[1,3)` は接するだけ。両方閉じれば3で重なる。判定は各 O(1)。

```python
l, r, s, e = 1, 3, 3, 5
print(l < e and s < r)    # False
print(l <= e and s <= r)  # 変更　閉区間なら True
```

N 室を Q 問すべて調べ直すと O(NQ)。質問の一語から、何を保持するか選び直す。

|欲しいもの|時間|最初に変える処理|
|---|---|---|
|[空き部屋の数](../contests/ABC489-C.md)|O((N+Q) log N)|開始と終了を別々に整列|
|[仕事を最大何件選べるか](../contests/paiza-scheduling.md)|O(N log N)|終了順に取り出す|
|[最大同時数](../techniques/prefix-sums-and-imos.md#imos)|O(T+N)|長さ T の整数時間軸で端に加減算|
|[和集合の長さ](../techniques/interval-merging.md)|O(N log N)|開始順に結合|

`[1,3),[3,5)` はマージできるが、同時数は1。和集合から元の室数は戻らない。

<a id="move"></a>

## 移動後の場所は？

`P=[2,3,2]` を1から3回たどると 1→2→3→2。行き先が一つの関数グラフ。K 歩を直接進む O(K)、補助 O(1)。

```python
p = [2, 3, 2]
x = 1
for _ in range(3):
    x = p[x-1]
print(x)  # 2
path, first = [], {}
x = 1
while x not in first:  # 変更　再訪までの道だけ保存
    first[x] = len(path)
    path.append(x)
    x = p[x-1]
start = first[x]
k = 101
print(path[k] if k < start else path[start + (k-start) % (len(path)-start)])
```

1始点なら平均 O(N) の準備と O(N) 空間、以後各 O(1)。1は閉路に戻らないから最初から周期で割れない。始点も多ければ [ダブリング](../algorithms/tree-and-doubling.md#doubling) を使う。[部屋の一斉移動](../contests/ABC488-D.md)は同時刻の位置、[交換](../contests/ABC489-D.md)は閉路上の人数を求める。

<a id="walk"></a>

## たどり着ける？

0↔1↔2 は0から2へ行ける。頂点 V 個、辺 E 本。隣を列挙して訪問済みを記録すれば O(V+E)、補助 O(V)。

```python
from collections import deque

g = [[1], [0, 2], [1]]
q = deque([0])
dist = [-1] * 3
dist[0] = 0
while q:
    x = q.popleft()
    for y in g[x]:
        if dist[y] == -1:
            dist[y] = dist[x] + 1  # 変更　True の印を距離に
            q.append(y)
print(dist[2] != -1, dist[2])  # True 2
```

印がないと往復を繰り返す。全辺1なら最短手数も分かる。直通10と2辺各1なら最少手数と最小費用は違う。[重み](05_graph.md#method-dijkstra)と[鍵の有無](../algorithms/dfs-bfs-states.md#key-state)を確認。

<a id="choices"></a>

## 選ぶ・選ばない？

`[2,3,5]` で5を作ると、2+3 と5がある。全列挙は O(N·2^N)。残りの選択肢が同じなら、同じ段階で同じ和に着いた後の判定を繰り返さなくてよい。

```python
from itertools import product

a = [2, 3, 5]
print(any(sum(v*b for v, b in zip(a, bits)) == 5
          for bits in product((0, 1), repeat=len(a))))
s = {0}
for v in a:
    s |= {x+v for x in s if x+v <= 5}  # 変更　到達した和だけ残す
print(5 in s)
```

目標 X、非負なら平均 O(NX)、補助 O(X)。通り数を聞かれたら集合では2通りを区別できない。[DPの変形](dp-practice.md#ways)へ。

<a id="answer"></a>

## 買える最大はいくつ？

1個3円、予算10円なら3個。候補を0から上限 U まで試す O(U) を、可否が1回だけ切り替わるなら O(log U) 回の判定へ。補助 O(1)。

```python
U = 10
print(max(k for k in range(U+1) if 3*k <= 10))
ok, ng = 0, U+1
while ng-ok > 1:
    mid = (ok+ng)//2  # 変更　可否が逆になる間を半分に
    if 3*mid <= 10:
        ok = mid
    else:
        ng = mid
print(ok)
```

「偶数個なら可」は真偽が交互になる。境界は1つでない。整列済みの値を探す [bisect](../python/bisect.md#py-bisect-right) と、式の可否を調べる [答えの探索](02_binary_search.md) を使い分ける。
