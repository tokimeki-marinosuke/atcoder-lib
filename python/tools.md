# キュー・ヒープ・組合せ

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[Python操作表](../catalog/python.md) · [困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

Python 3.11。N は要素数、K は異なるキー数、L は文字数。時間は通常の整数・キーでの目安。空間は操作に必要な追加分を中心に示し、元の列を保持すればその分も必要です。

<a id="py-deque"></a>

## collections.deque

**両端から入れて両端から取り出す**

```python
from collections import deque

q = deque([2])
q.append(3)
q.appendleft(1)
print(q.popleft(), q.pop(), list(q))
```

実行結果

```text
1 3 [2]
```

- 引数　初期列を省略すると空。maxlen=None。追加は値1個、取り出しは引数なし
- 戻り値・添字　追加は None、pop は右端、popleft は左端の値
- 元の値　キューを変更
- 時間　生成 O(N)・両端 各 O(1)。空間　全体 O(N)
- 失敗例　空からの取り出しは IndexError。maxlen 指定時は反対端が落ちる

[ABC489 D　Christmas Wish Exchange](../contests/ABC489-D.md)（全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)・希望どおり交換できる最大人数） · [ABC304 C　Virus](../contests/ABC304-C.md)（O(N²)・最後に感染した人の判定）

[操作表へ戻る](../catalog/python.md)

<a id="py-counter"></a>

## Counter(a)

**値の頻度を一度に数える**

```python
from collections import Counter

c = Counter([2, 1, 2])
print(c[2], c[3], 3 in c)
```

実行結果

```text
2 0 False
```

- 引数　iterable または対応表。省略時は空
- 戻り値・添字　Counter。未登録の添字参照は0
- 元の値　参照だけでは登録しない
- 時間　構築 平均 O(N)・参照 平均 O(1)。空間　O(K)
- 失敗例　0に減らしたキーは消えない

[ABC488 B　Abstract](../catalog/notes.md#abc488-b)（平均 O(N)・各文字を一度だけ出力） · [種類ごとの数](../learning-notes/basics.md#frequency)（平均 O(N)・同じ入力で配列・辞書・Counterを比較）

[操作表へ戻る](../catalog/python.md)

<a id="py-defaultdict"></a>

## defaultdict(list)

**値ごとに出現位置をまとめる**

```python
from collections import defaultdict

d = defaultdict(list)
for i, x in enumerate([2, 1, 2]):
    d[x].append(i)
print(d[2])
```

実行結果

```text
[0, 2]
```

- 引数　第1引数は生成関数。省略または None で通常の不在エラー
- 戻り値・添字　不在の添字参照で新しい list
- 元の値　添字参照で登録。get は登録しない
- 時間　1件 平均償却 O(1)・全体 平均 O(N)。空間　保存 O(N+K)
- 失敗例　list() を渡すと生成関数にならない

[ABC483 C　Second Choice Election](../contests/ABC483-C.md)（O(N+M)・候補ごとの当選者） · [種類ごとの数](../learning-notes/basics.md#frequency)（平均 O(N)・同じ入力で配列・辞書・Counterを比較）

[操作表へ戻る](../catalog/python.md)

<a id="py-heap"></a>

## heapq.heappush / heappop

**最小値を繰り返し取り出す**

```python
import heapq

h = [4, 1]
heapq.heapify(h)
heapq.heappush(h, 2)
print(heapq.heappop(h), h[0])
```

実行結果

```text
1 2
```

- 引数　heapify と heappop は list、heappush はさらに値1個
- 戻り値・添字　構築・追加は None、取り出しは最小値
- 元の値　リストをヒープとして更新
- 時間　構築 O(N)・追加と削除 O(log N)・先頭 O(1)。空間　全体 O(N)
- 失敗例　全体は整列されていない。最大なら符号を反転。空からは取り出せない

[ABC141 D　Powerful Discount Tickets](../catalog/notes.md#abc141-d)（O(N+M log N)・会計の最小値）

[操作表へ戻る](../catalog/python.md)

<a id="py-product"></a>

## itertools.product

**各回の選択を直積で列挙**

```python
from itertools import product

print(list(product([0, 1], repeat=2)))
```

実行結果

```text
[(0, 0), (0, 1), (1, 0), (1, 1)]
```

- 引数　iterable を並べる。repeat=r は繰り返し回数、既定1
- 戻り値・添字　タプルのイテレータ
- 元の値　元のリストは不変
- 時間　N択をr回、全要素を読むと O(r·N^r)。空間　1列の反復 O(N+r)、保存分は別
- 失敗例　全部 list にすると指数個を保持する

[ABC489 D　Christmas Wish Exchange](../contests/ABC489-D.md)（全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)・希望どおり交換できる最大人数）

[操作表へ戻る](../catalog/python.md)

<a id="py-combinations"></a>

## itertools.combinations

**異なる位置から順序を無視して選ぶ**

```python
from itertools import combinations

print(list(combinations('abc', 2)))
```

実行結果

```text
[('a', 'b'), ('a', 'c'), ('b', 'c')]
```

- 引数　iterable と選ぶ数 r
- 戻り値・添字　入力順を保つタプルのイテレータ
- 元の値　元の列は不変
- 時間　全要素を読むと O(r·C(N,r))。空間　O(N+r)、保存分は別
- 失敗例　同じ値が複数あると同じタプルも出る

[ABC484 D　Move One Card Left](../techniques/count-distinct-left-moves.md)（全配列生成 O(N³) → 代表選択・頻度 O(N)・異なる結果の列の数） · [2人を選ぶ](../learning-notes/basics.md#pairs)（O(N²) → 平均 O(N)・和がXの異なる添字を過去の頻度で数える）

[操作表へ戻る](../catalog/python.md)

<a id="py-permutations"></a>

## itertools.permutations

**選ぶ順番も列挙する**

```python
from itertools import permutations

print(len(list(permutations('abc', 2))))
```

実行結果

```text
6
```

- 引数　iterable と任意の長さ r。省略で全長
- 戻り値・添字　順列のタプルを順に返す
- 元の値　元の列は不変
- 時間　全要素を読むと O(r·P(N,r))。空間　O(N+r)、保存分は別
- 失敗例　全長 N では N! 通り。同じ値でも位置で区別

[ABC484 C　Move One Card](../contests/C-Move-One-Card.md)（O(N)・AをBにできるか） · [制約と計算量の一覧](../learning-notes/cost.md)（走査 O(NQ)・準備後 O(Q log N)・20万の積と前処理、空間を比較）

[操作表へ戻る](../catalog/python.md)

<a id="py-accumulate"></a>

## itertools.accumulate

**先頭に0を付けて累積和を作る**

```python
from itertools import accumulate

s = list(accumulate([3, 5, 2], initial=0))
print(s, s[3]-s[1])
```

実行結果

```text
[0, 3, 8, 10] 7
```

- 引数　iterable、関数省略で加算、initial 省略なら先頭の追加なし
- 戻り値・添字　累積値のイテレータ
- 元の値　元の列は不変
- 時間　全体 O(N)。空間　逐次 O(1)・保存 O(N)
- 失敗例　initial=0 のとき長さは N+1。添字をそろえる

[自作予想D　Santa Claus and Snow](../contests/predictions/2026-christmas/D.md)（O(N log N)・届けられる範囲内の子供の人数の和を最大化） · [累積和](../techniques/prefix-sums-and-imos.md#prefix)（O(N+Q)・左端までの合計を引く）

[操作表へ戻る](../catalog/python.md)
