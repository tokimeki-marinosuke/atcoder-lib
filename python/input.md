# 入力・出力とループ

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[Python操作表](../catalog/python.md) · [困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

Python 3.11。N は要素数、K は異なるキー数、L は文字数。時間は通常の整数・キーでの目安。空間は操作に必要な追加分を中心に示し、元の列を保持すればその分も必要です。

<a id="py-input"></a>

## input()

**1行を文字列として読む**

標準入力

```text
 ABC
```

```python
s = input()
print(repr(s))
```

実行結果

```text
' ABC'
```

- 引数　引数なし。任意の prompt は出力される
- 戻り値・添字　末尾の改行を除く str
- 元の値　入力を1行消費
- 時間　O(L)。空間　O(L)
- 失敗例　空白は残る。EOF は EOFError。ジャッジで案内を出さない

[ABC488 A　AB](../catalog/notes.md#abc488-a)（O(1)・順に選んでUを作れるか）

[操作表へ戻る](../catalog/python.md)

<a id="py-readline"></a>

## sys.stdin.readline()

**複数行の数値を読む**

標準入力

```text
2
1 2
3 4
```

```python
import sys
input = sys.stdin.readline
n = int(input())
rows = [list(map(int, input().split())) for _ in range(n)]
print(rows)
```

実行結果

```text
[[1, 2], [3, 4]]
```

- 引数　引数なしで1行。任意の size は最大文字数
- 戻り値・添字　改行があれば含む str。EOF は空文字列
- 元の値　入力位置が進む
- 時間　1行 O(L)。空間　1行 O(L)、保存は全入力分
- 失敗例　文字列なら改行を除く。整数変換は前後の空白を許す

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）

[操作表へ戻る](../catalog/python.md)

<a id="py-int"></a>

## int(s)

**整数1個を受け取る**

標準入力

```text
42
```

```python
n = int(input())
print(n + 1)
```

実行結果

```text
43
```

- 引数　数または文字列。文字列の基数は既定10。引数なしなら0
- 戻り値・添字　int
- 元の値　変えない
- 時間　通常の整数 O(1)。空間　O(1)
- 失敗例　int('3.5') は ValueError。巨大な十進文字列は桁数に依存

[ABC487 A　Inch](../catalog/notes.md#abc487-a)（O(1)・身長比較）

[操作表へ戻る](../catalog/python.md)

<a id="py-map"></a>

## map(int, ...)

**N Q を空白で区切って読む**

標準入力

```text
3 4
```

```python
it = map(int, input().split())
N, Q = it
print(N, Q, list(it))
```

実行結果

```text
3 4 []
```

- 引数　関数と1本以上の iterable。複数なら最短まで
- 戻り値・添字　遅延イテレータ。展開時に各値を変換
- 元の値　元のリストは不変。イテレータは消費
- 時間　生成 O(1)・全消費 O(N)。空間　変換器 O(1)、split は入力分
- 失敗例　再利用するなら最初に list 化。2変数に3要素は展開できない

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）

[操作表へ戻る](../catalog/python.md)

<a id="py-print"></a>

## print(*a)

**リストを空白区切りで出力**

```python
a = [2, 3]
print(*a)
print(*a, sep=',', end='!')
```

実行結果

```text
2 3
2,3!
```

- 引数　任意個。sep は空白、end は改行、file は標準出力、flush は False が既定
- 戻り値・添字　None
- 元の値　出力のみ
- 時間　O(出力長+N)。空間　展開 O(N)
- 失敗例　print(a) は括弧も出す。巨大な展開に注意

[ABC213 C　Reorder Cards](../contests/ABC213-C.md)（O(N log N)・残った座標を元の順で出す）

[操作表へ戻る](../catalog/python.md)

<a id="py-range"></a>

## range(start, stop, step)

**終端を除いて逆順に回す**

```python
print(list(range(3)))
print(list(range(2, -1, -1)))
```

実行結果

```text
[0, 1, 2]
[2, 1, 0]
```

- 引数　整数 stop 必須。start=0、step=1。step は0以外
- 戻り値・添字　range。終端 stop は含まない
- 元の値　不変
- 時間　生成 O(1)・走査 O(N)。空間　O(1)、list 化 O(N)
- 失敗例　逆順で0を含めるなら stop は -1

[paiza B185　L・O・V・E](../contests/paiza-B185.md)（位置の全探索 O(N⁴) → 部分列DP O(N)・位置の選び方の総数）

[操作表へ戻る](../catalog/python.md)

<a id="py-enumerate"></a>

## enumerate(a, start=0)

**添字と値を同時に取る**

```python
for i, v in enumerate([8, 5], 1):
    print(i, v)
```

実行結果

```text
1 8
2 5
```

- 引数　iterable と任意の開始番号 int
- 戻り値・添字　(番号, 値) を順に返す
- 元の値　元のリストは変えない
- 時間　全体 O(N)。空間　O(1)
- 失敗例　開始番号を1にしても配列の先頭添字は0

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）

[操作表へ戻る](../catalog/python.md)

<a id="py-zip"></a>

## zip(a, b)

**対応する値を組にする**

```python
print(list(zip([1, 2], [3])))
```

実行結果

```text
[(1, 3)]
```

- 引数　任意個の iterable。strict=False が既定
- 戻り値・添字　タプルのイテレータ。最短まで
- 元の値　入力イテレータを消費
- 時間　2本の走査 O(min(N,M))。空間　2本なら O(1)、保存分は別
- 失敗例　長さ違いを検出するなら strict=True（3.10以降）。別々にソートした後の組は元に戻らない

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）

[操作表へ戻る](../catalog/python.md)

<a id="py-indexing"></a>

## a[i] と a[-1]

**人番号を0始まりに変える**

```python
a = [7, 8, 9]
p = 1
print(a[p-1], a[-1])
```

実行結果

```text
7 9
```

- 引数　リストと整数添字。−N から N−1
- 戻り値・添字　指定要素。−1 は末尾
- 元の値　読むだけ
- 時間　O(1)。空間　O(1)
- 失敗例　p=0 を引くと想定外に末尾を読める。空なら IndexError

[ABC489 D　Christmas Wish Exchange](../contests/ABC489-D.md)（全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)・希望どおり交換できる最大人数）

[操作表へ戻る](../catalog/python.md)

<a id="py-break"></a>

## break / continue

**飛ばすかループを抜けるか**

```python
for v in [0, 1, 2, 3]:
    if v == 0:
        continue
    if v == 2:
        break
    print(v)
```

実行結果

```text
1
```

- 引数　引数なし。最も内側のループで使う
- 戻り値・添字　continue は次の周、break はループ終了
- 元の値　ループ制御のみ
- 時間　制御1回 O(1)。空間　O(1)
- 失敗例　while の更新を continue で飛ばすと無限ループ

[ABC487 B　D/vided by 2](../contests/ABC487-B.md)（逐次加算 O(1)（最大8枚） → 等比数列 O(1)（最大8枚）・満足度が目標以上になる最初の枚数）

[操作表へ戻る](../catalog/python.md)
