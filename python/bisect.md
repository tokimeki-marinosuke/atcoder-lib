# 二分探索と並べ替え

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[Python操作表](../catalog/python.md) · [困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

Python 3.11。N は要素数、K は異なるキー数、L は文字数。時間は通常の整数・キーでの目安。空間は操作に必要な追加分を中心に示し、元の列を保持すればその分も必要です。

<a id="py-bisect-right"></a>

## bisect_right(a, x)

**同じ値を通過して x 以下の個数を得る**

```python
from bisect import bisect_left, bisect_right

a = [1, 3, 5, 5, 5, 7, 9]
l = bisect_left(a, 5)   # 2
r = bisect_right(a, 5)  # 5
print(a[:l], a[l:r], a[r:])
```

実行結果

```text
[1, 3] [5, 5, 5] [7, 9]
```

- 引数　必須は昇順配列 a と比較可能な値 x。lo=0, hi=len(a), key=None
- 戻り値・添字　0始まりで x より大きい最初の位置。全域なら0〜len(a)
- 元の値　不変
- 時間　O(log N)。空間　探索 O(1)
- 失敗例　戻り値は位置。最後の一致添字と1ずれる

最後の5の添字は4。戻り値 r は5。`a[r]` を読めるのは `r < len(a)` のときだけ。存在確認は `l < len(a) and a[l] == x`。最後の一致は `l < r` のときだけ `r-1`。スライスは説明用のコピーで、合計 O(N) 時間・空間を使う。

|求める数|全域|x=5|部分範囲 [lo,hi)|
|---|---|---|---|
|x 未満|`l`|2|`l-lo`|
|x 以下|`r`|5|`r-lo`|
|x 以上|`len(a)-l`|5|`hi-l`|
|x より大きい|`len(a)-r`|2|`hi-r`|
|x と等しい|`r-l`|3|`r-l`|

`a=[1,2,4,6,8,10]` なら x が 4, 5, 10 の順に (l,r) は (2,3), (3,3), (5,6)。4以上は4個、4以下は3個。5は存在しない。空配列なら (0,0)、全一致なら (0,N)、最小未満なら (0,0)、最大超過なら (N,N)。

左端 L ≤ 右端 R のとき、閉区間 `[L,R]` は `bisect_right(a,R) - bisect_left(a,L)`、半開区間 `[L,R)` は `bisect_left(a,R) - bisect_left(a,L)`。未ソートの `[5,1,3]` に2を入れる境界は保証されない。先に O(N log N) で整列するか、元順が必要なら別の方法を選ぶ。挿入そのものは最悪 O(N)。

### 範囲指定と key

最初の配列で `bisect_right(a,5,3,6)` は5。範囲内で5以下は `5-3=2` 個。位置は元配列基準のまま。Python 3.10 以降のキーワード専用 `key` は要素だけに適用される。`bisect_right([(2,'a'),(5,'b')], 2, key=lambda p: p[0])` は1。検索値には既に比較できる値を渡す。[Python 3.11 リファレンス](https://docs.python.org/ja/3.11/library/bisect.html)

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数） · [自作予想D　Santa Claus and Snow](../contests/predictions/2026-christmas/D.md)（O(N log N)・届けられる範囲内の子供の人数の和を最大化） · [`bisect_left(a, x)`](bisect.md#py-bisect-left)（O(log N)・x 未満を数え、全体から引いて x 以上の個数を得る）

[操作表へ戻る](../catalog/python.md)

<a id="py-bisect-left"></a>

## bisect_left(a, x)

**x 未満を数え、全体から引いて x 以上の個数を得る**

```python
from bisect import bisect_left

a = [1, 2, 4, 6, 8, 10]
l = bisect_left(a, 4)
print(l, len(a)-l)
```

実行結果

```text
2 4
```

- 引数　必須は昇順配列 a と値 x。lo=0, hi=len(a), key=None。key は要素だけに適用
- 戻り値・添字　x 以上の最初の位置。なければ hi
- 元の値　不変
- 時間　O(log N)。空間　O(1)
- 失敗例　未満と以下は等しい要素があると異なる。[境界4式と存在確認](#py-bisect-right)を参照

[ABC231 C　Counting 2](../contests/ABC231-C.md)（毎回走査 O(NQ) → ソート・二分探索 O((N+Q) log N)・指定値以上の人数） · [ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数） · [`bisect_right(a, x)`](bisect.md#py-bisect-right)（O(log N)・同じ値を通過して x 以下の個数を得る）

[操作表へ戻る](../catalog/python.md)

<a id="py-insort"></a>

## insort(a, x)

**昇順を保って挿入**

```python
from bisect import insort

a = [1, 4]
insort(a, 3)
print(a)
```

実行結果

```text
[1, 3, 4]
```

- 引数　昇順リストと値。lo=0, hi=len(a), key=None
- 戻り値・添字　None。既定は右に入れる
- 元の値　リストを変更
- 時間　最悪 O(N)。空間　追加1枠、再確保時 O(N)
- 失敗例　key は探索時に挿入値にもかかる。繰り返すと二乗になり得る

[ABC231 C　Counting 2](../contests/ABC231-C.md)（毎回走査 O(NQ) → ソート・二分探索 O((N+Q) log N)・指定値以上の人数） · [`list.insert(i, x)`](lists.md#py-insert)（最悪 O(N)・指定位置の前に挿入する）

[操作表へ戻る](../catalog/python.md)

<a id="py-sort"></a>

## list.sort()

**元のリストを降順にする**

```python
a = [3, 1, 2]
r = a.sort(reverse=True)
print(a, r)
```

実行結果

```text
[3, 2, 1] None
```

- 引数　引数なしで昇順。任意の key=None, reverse=False はキーワード指定
- 戻り値・添字　None
- 元の値　破壊的に並べ替える
- 時間　最悪 O(N log N)。空間　最悪 O(N)
- 失敗例　a = a.sort() で元を失う

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数） · [`sorted(a, key=...)`](bisect.md#py-sorted)（最悪 O(N log N)・元の番号を残し複数条件で安定ソート）

[操作表へ戻る](../catalog/python.md)

<a id="py-sorted"></a>

## sorted(a, key=...)

**元の番号を残し複数条件で安定ソート**

```python
a = [4, 7, 7]
print(sorted(enumerate(a, 1), key=lambda p: (-p[1], p[0])))
```

実行結果

```text
[(2, 7), (3, 7), (1, 4)]
```

- 引数　iterable 必須。key=None, reverse=False。タプルは左から比較
- 戻り値・添字　新しい list。同じキーの元順を保つ
- 元の値　元のリストは不変
- 時間　最悪 O(N log N)。空間　O(N)
- 失敗例　reverse=True は全条件が逆。得点だけ降順なら負号を使う

[ABC142 C　Go to School](../catalog/notes.md#abc142-c)（O(N)・来た順の番号） · [ABC483 C　Second Choice Election](../contests/ABC483-C.md)（O(N+M)・候補ごとの当選者）

[操作表へ戻る](../catalog/python.md)
