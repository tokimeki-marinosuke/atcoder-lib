# 数と集計

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[Python操作表](../catalog/python.md) · [困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

Python 3.11。N は要素数、K は異なるキー数、L は文字数。時間は通常の整数・キーでの目安。空間は操作に必要な追加分を中心に示し、元の列を保持すればその分も必要です。

<a id="py-floor"></a>

## // と %

**負数を含む商・余り・切り上げ**

```python
a, b = -7, 3
print(a//b, a%b, -(-a//b))
```

実行結果

```text
-3 2 -2
```

- 引数　整数 a と非ゼロの整数 b
- 戻り値・添字　床、余り。天井は -(-a//b)
- 元の値　不変
- 時間　O(1)。空間　O(1)
- 失敗例　0方向の切り捨てとは違う。a=(a//b)*b+a%b

[ABC141 D　Powerful Discount Tickets](../catalog/notes.md#abc141-d)（O(N+M log N)・会計の最小値）

[操作表へ戻る](../catalog/python.md)

<a id="py-abs"></a>

## abs(x)

**原点からの距離を出す**

```python
print(abs(-8))
```

実行結果

```text
8
```

- 引数　数値1個
- 戻り値・添字　整数の絶対値は int
- 元の値　不変
- 時間　O(1)。空間　O(1)
- 失敗例　左右の向きも必要なら元の符号を残す

[自作予想D　Santa Claus and Snow](../contests/predictions/2026-christmas/D.md)（O(N log N)・届けられる範囲内の子供の人数の和を最大化）

[操作表へ戻る](../catalog/python.md)

<a id="py-min"></a>

## min(a)

**一番小さい値を探す**

```python
a = [-5, -2]
print(min(a), min([], default=0))
```

実行結果

```text
-5 0
```

- 引数　iterable または複数の値。key=None。空対策の default は iterable 版のみ
- 戻り値・添字　条件を満たす最初の最良値
- 元の値　元のリストは不変
- 時間　O(N)。空間　O(1)
- 失敗例　空で既定値なしは ValueError。負数だけの最大を0で初期化しない

[ABC484 B　Nineball](../catalog/notes.md#abc484-b)（O(K)・次に狙う番号） · [ABC483 C　Second Choice Election](../contests/ABC483-C.md)（O(N+M)・候補ごとの当選者）

[操作表へ戻る](../catalog/python.md)

<a id="py-max"></a>

## max(a)

**一番大きい値を探す**

```python
a = [-5, -2]
print(max(a), max([], default=0))
```

実行結果

```text
-2 0
```

- 引数　iterable または複数の値。key=None。空対策の default は iterable 版のみ
- 戻り値・添字　条件を満たす最初の最良値
- 元の値　元のリストは不変
- 時間　O(N)。空間　O(1)
- 失敗例　空で既定値なしは ValueError。負数だけの最大を0で初期化しない

[ABC484 B　Nineball](../catalog/notes.md#abc484-b)（O(K)・次に狙う番号） · [ABC483 C　Second Choice Election](../contests/ABC483-C.md)（O(N+M)・候補ごとの当選者）

[操作表へ戻る](../catalog/python.md)

<a id="py-sum"></a>

## sum(a, start=0)

**合計や真の個数を得る**

```python
a = [1, 4, 2]
print(sum(a), sum(x <= 2 for x in a))
```

実行結果

```text
7 2
```

- 引数　数値の iterable と初期値。省略で0
- 戻り値・添字　合計。空なら初期値
- 元の値　リストは不変
- 時間　O(N)。空間　逐次 O(1)
- 失敗例　毎回スライスして足すと線形。文字列には join

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）

[操作表へ戻る](../catalog/python.md)

<a id="py-any"></a>

## any(a) / all(a)

**一つでも真か、全部真か**

```python
print(any([]), all([]), all(x > 0 for x in [2, 3]))
```

実行結果

```text
False True True
```

- 引数　iterable 1本
- 戻り値・添字　bool。結果が決まると打ち切り
- 元の値　イテレータは途中まで消費
- 時間　最悪 O(N)。空間　逐次 O(1)
- 失敗例　空の all は真。非空も必要なら長さを確認

[ABC484 C　Move One Card](../contests/C-Move-One-Card.md)（O(N)・AをBにできるか）

[操作表へ戻る](../catalog/python.md)

<a id="py-gcd"></a>

## math.gcd(a, b)

**最大公約数を求める**

```python
from math import gcd
print(gcd(-12, 18))
```

実行結果

```text
6
```

- 引数　整数を任意個。引数なしは0
- 戻り値・添字　非負の整数
- 元の値　不変
- 時間　2整数で O(log(min(|a|,|b|)+2)) 回の剰余が目安。空間　O(1)
- 失敗例　gcd(0,0)=0 なので約分時に注意

[ABC070 C　Multiple Clocks](../catalog/notes.md#abc070-c)（O(N log A)・同時に鳴る最初の正の時刻）

[操作表へ戻る](../catalog/python.md)

<a id="py-isqrt"></a>

## math.isqrt(n)

**平方根の床を整数で得る**

```python
from math import isqrt
print(isqrt(24), isqrt(25))
```

実行結果

```text
4 5
```

- 引数　非負整数1個
- 戻り値・添字　二乗が n 以下の最大の整数
- 元の値　不変
- 時間　固定幅 O(1)・多倍長は桁数依存。空間　固定幅 O(1)
- 失敗例　負数は ValueError。浮動小数の丸めを避ける

[ABC488 G　Simple Math ?](../catalog/notes.md#abc488-g)（O(TN) 回の isqrt・床の総和）

[操作表へ戻る](../catalog/python.md)

<a id="py-inf"></a>

## float('inf')

**未到達を無限大にする**

```python
inf = float('inf')
print(min(inf, 7), inf + 1 == inf)
```

実行結果

```text
7 True
```

- 引数　文字列 'inf'。負は '-inf'
- 戻り値・添字　浮動小数
- 元の値　不変
- 時間　O(1)。空間　O(1)
- 失敗例　未到達のまま int にできない。整数の番兵なら上限より大きくする

[ABC099 C　Strange Bank](../catalog/notes.md#abc099-c)（O(N log N)・N円を作る最少回数） · [最小費用DP](../learning-notes/dp-practice.md#minimum)（O(NX)・不可能は無限大、起点0）

[操作表へ戻る](../catalog/python.md)

<a id="py-pairs"></a>

## n*(n-1)//2

**同じ部屋の2人の組数を数える**

```python
n = 4
print(n*(n-1)//2)
```

実行結果

```text
6
```

- 引数　人数 n は0以上の整数
- 戻り値・添字　異なる2人を順序なしで選ぶ数
- 元の値　不変
- 時間　O(1)。空間　O(1)
- 失敗例　n*n は自分自身と逆順を数える

[ABC488 D　Moving Rooms](../contests/ABC488-D.md)（全員のリストを移す O(N²) → 関数グラフ・ダブリング O(N log N)・いつか同じ場所に集まる組数）

[操作表へ戻る](../catalog/python.md)
