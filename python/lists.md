# リストと文字列

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[Python操作表](../catalog/python.md) · [困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

Python 3.11。N は要素数、K は異なるキー数、L は文字数。時間は通常の整数・キーでの目安。空間は操作に必要な追加分を中心に示し、元の列を保持すればその分も必要です。

<a id="py-swap"></a>

## a[i], a[j] = a[j], a[i]

**リストの2要素を交換する**

```python
a = [30, 10, 20]
a[0], a[1] = a[1], a[0]
print(a)
```

実行結果

```text
[10, 30, 20]
```

- 引数　リストと有効な2つの添字
- 戻り値・添字　代入文なので戻り値なし
- 元の値　元のリストの2位置が入れ替わる
- 時間　O(1)。空間　O(1)
- 失敗例　値から添字を引く辞書も使っている場合は、移動する2値の位置も更新する

[逆引き辞書・リストと位置管理](../techniques/inverse-positions.md)（構築 平均 O(N)・参照 平均 O(1)・値から添字を引き、交換と一緒に位置を更新する） · [数列の並べ替え・最小交換回数](../techniques/swap-sorting.md)（順列 O(N)・ソート込み 平均 O(N log N)・交換操作を出力し、任意の目標配列へ最小回数で変換） · [ABC350 C　Sort](../contests/ABC350-C.md)（逆引き辞書＋ソート 平均 O(N log N) → 逆引きリスト O(N) → 巡回置換 O(N)・昇順にする交換操作を出力）

[操作表へ戻る](../catalog/python.md)

<a id="py-list"></a>

## list(a) と内包表記

**初期化して条件に合う値を集める**

```python
a = [0] * 3
print(a, [i*i for i in range(5) if i % 2 == 0])
```

実行結果

```text
[0, 0, 0] [0, 4, 16]
```

- 引数　list は任意の iterable。省略で空。繰り返し数は整数
- 戻り値・添字　新しい list
- 元の値　元の列は不変
- 時間　O(N)。空間　O(N)
- 失敗例　可変要素を掛け算で複製すると参照を共有する

[ABC489 D　Christmas Wish Exchange](../contests/ABC489-D.md)（全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)・希望どおり交換できる最大人数）

[操作表へ戻る](../catalog/python.md)

<a id="py-matrix"></a>

## 二次元リスト

**行ごとに別の配列を作る**

```python
a = [[0] * 2 for _ in range(2)]
a[0][1] = 5
print(a)
```

実行結果

```text
[[0, 5], [0, 0]]
```

- 引数　高さ H、幅 W は非負整数
- 戻り値・添字　a[行][列] の順
- 元の値　代入した行だけ変更
- 時間　O(HW)。空間　O(HW)
- 失敗例　[[0]*W]*H は全行が同じ。1か所の更新が全行に出る

[ABC487 C　Melonpan](../contests/ABC487-C.md)（O(N²)・端から端まで食べる最小マス数）

[操作表へ戻る](../catalog/python.md)

<a id="py-copy"></a>

## list.copy()

**浅いコピーと行のコピーを分ける**

```python
a = [[1]]
b = a.copy()
c = [row[:] for row in a]
a[0][0] = 7
print(b, c)
```

実行結果

```text
[[7]] [[1]]
```

- 引数　引数なし
- 戻り値・添字　外側が別の list
- 元の値　要素の参照は共有
- 時間　浅い O(N)・行ごと O(HW)。空間　O(N)・O(HW)
- 失敗例　b=a では外側も同じ。さらに深い入れ子は行のコピーでも共有

[paiza B178　温度分布マップ](../contests/paiza-B178.md)（同時更新 O(NM(N+M)) → 多始点BFS O(NM)・各マスの確定温度）

[操作表へ戻る](../catalog/python.md)

<a id="py-append"></a>

## list.append(x)

**末尾に1個追加する**

```python
a = [1]
r = a.append([2, 3])
print(a, r)
```

実行結果

```text
[1, [2, 3]] None
```

- 引数　任意の値1個
- 戻り値・添字　None
- 元の値　末尾にその値を追加
- 時間　償却 O(1)。空間　追加1枠、再確保時 O(N)
- 失敗例　a = a.append(x) で a が None になる

[ABC488 D　Moving Rooms](../contests/ABC488-D.md)（全員のリストを移す O(N²) → 関数グラフ・ダブリング O(N log N)・いつか同じ場所に集まる組数） · [`list.extend(values)`](lists.md#py-extend)（償却 O(M)・配列をまとめる。末尾に中身を順に足す）

[操作表へ戻る](../catalog/python.md)

<a id="py-extend"></a>

## list.extend(values)

**配列をまとめる。末尾に中身を順に足す**

```python
a = [1]
a.extend([2, 3])
print(a)
```

実行結果

```text
[1, 2, 3]
```

- 引数　必須の iterable 1本、長さ M
- 戻り値・添字　None
- 元の値　受け手を変更。渡したリストは不変
- 時間　償却 O(M)。空間　追加 M 枠。再確保時 O(N+M)
- 失敗例　append([2,3]) は入れ子。文字列を extend すると1文字ずつ入る

[ABC488 D　Moving Rooms](../contests/ABC488-D.md)（全員のリストを移す O(N²) → 関数グラフ・ダブリング O(N log N)・いつか同じ場所に集まる組数） · [`list.append(x)`](lists.md#py-append)（償却 O(1)・末尾に1個追加する）

[操作表へ戻る](../catalog/python.md)

<a id="py-pop"></a>

## list.pop(i=-1)

**末尾と先頭から取り出す**

```python
a = [4, 5, 6]
print(a.pop(), a.pop(0), a)
```

実行結果

```text
6 4 [5]
```

- 引数　整数添字を省略すると末尾
- 戻り値・添字　削除した値
- 元の値　1個短くなる
- 時間　末尾 償却 O(1)・先頭 O(N)。空間　通常 O(1)
- 失敗例　空なら IndexError。先頭を繰り返し取るなら deque

[ABC489 D　Christmas Wish Exchange](../contests/ABC489-D.md)（全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)・希望どおり交換できる最大人数） · [`collections.deque`](tools.md#py-deque)（生成 O(N)・両端 各 O(1)・両端から入れて両端から取り出す）

[操作表へ戻る](../catalog/python.md)

<a id="py-insert"></a>

## list.insert(i, x)

**指定位置の前に挿入する**

```python
a = [1, 3]
a.insert(1, 2)
print(a)
```

実行結果

```text
[1, 2, 3]
```

- 引数　整数添字と値
- 戻り値・添字　None
- 元の値　後ろをずらす
- 時間　最悪 O(N)。空間　追加1枠、再確保時 O(N)
- 失敗例　探索が速くても要素の移動が残る

[ABC484 C　Move One Card](../contests/C-Move-One-Card.md)（O(N)・AをBにできるか） · [`insort(a, x)`](bisect.md#py-insort)（最悪 O(N)・昇順を保って挿入）

[操作表へ戻る](../catalog/python.md)

<a id="py-remove"></a>

## list.remove(x)

**最初に一致した値を消す**

```python
a = [2, 3, 2]
a.remove(2)
print(a)
```

実行結果

```text
[3, 2]
```

- 引数　値1個
- 戻り値・添字　None
- 元の値　先頭の一致を削除
- 時間　O(N)。空間　通常 O(1)
- 失敗例　添字指定は pop。見つからないと ValueError

[ABC484 C　Move One Card](../contests/C-Move-One-Card.md)（O(N)・AをBにできるか）

[操作表へ戻る](../catalog/python.md)

<a id="py-index"></a>

## list.index(x)

**最初の一致位置を知る**

```python
print([4, 2, 4].index(4, 1))
```

実行結果

```text
2
```

- 引数　値。任意の start=0, stop=長さで半開区間
- 戻り値・添字　元の列の0始まりの添字
- 元の値　不変
- 時間　O(N)。空間　O(1)
- 失敗例　存在しないと ValueError。毎回検索すると二重ループ

[ABC231 C　Counting 2](../contests/ABC231-C.md)（毎回走査 O(NQ) → ソート・二分探索 O((N+Q) log N)・指定値以上の人数）

[操作表へ戻る](../catalog/python.md)

<a id="py-count"></a>

## list.count(x)

**指定値の出現回数**

```python
print([1, 1, 3].count(1))
```

実行結果

```text
2
```

- 引数　値1個
- 戻り値・添字　int。不在は0
- 元の値　不変
- 時間　O(N)。空間　O(1)
- 失敗例　種類ごとに繰り返すなら Counter

[ABC488 C　Swap to Gather 2](../catalog/notes.md#abc488-c)（O(N)・最小交換回数） · [`Counter(a)`](tools.md#py-counter)（構築 平均 O(N)・参照 平均 O(1)・値の頻度を一度に数える）

[操作表へ戻る](../catalog/python.md)

<a id="py-slice"></a>

## a[start:stop:step]

**部分列をコピーする**

```python
a = [1, 2, 3, 4]
print(a[1:3], a[::-1])
```

実行結果

```text
[2, 3] [4, 3, 2, 1]
```

- 引数　整数を省略可。既定で全体、刻み1。逆順時は右から左へ
- 戻り値・添字　stop を除いた新しい list
- 元の値　浅いコピー
- 時間　取得 M 個で O(M)。空間　O(M)
- 失敗例　ループ内で a[:i] を作り続けると合計 O(N²)

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）

[操作表へ戻る](../catalog/python.md)

<a id="py-split"></a>

## str.split(sep=None)

**入力を空白で分ける**

```python
print(' a  b '.split(), 'a,,b'.split(','))
```

実行結果

```text
['a', 'b'] ['a', '', 'b']
```

- 引数　区切り文字を省略すれば連続空白をまとめる。maxsplit=-1 は制限なし
- 戻り値・添字　list[str]
- 元の値　不変
- 時間　空白分割 O(L)。空間　O(L)
- 失敗例　split(' ') は連続スペースで空文字を作る

[ABC489 C　Meeting Room Reservation](../contests/ABC489-C.md)（全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)・会議中ずっと空いている部屋の数）

[操作表へ戻る](../catalog/python.md)

<a id="py-strip"></a>

## str.strip() / str.rstrip()

**末尾の改行だけ除く**

```python
s = ' a \n'
print(repr(s.strip()), repr(s.rstrip('\n')))
```

実行結果

```text
'a' ' a '
```

- 引数　除去する文字の集合を文字列で指定。省略で空白類
- 戻り値・添字　strip は両端、rstrip は右端を削った str
- 元の値　不変
- 時間　O(L)。空間　O(L)
- 失敗例　rstrip('ab') は接尾辞 ab の削除とは異なる

[ABC488 A　AB](../catalog/notes.md#abc488-a)（O(1)・順に選んでUを作れるか）

[操作表へ戻る](../catalog/python.md)

<a id="py-join"></a>

## str.join(values)

**数列を1行の文字列に結合**

```python
print(' '.join(map(str, [2, 3])))
```

実行結果

```text
2 3
```

- 引数　区切り文字と文字列の iterable
- 戻り値・添字　連結した str
- 元の値　不変
- 時間　O(合計長+N)。空間　O(合計長+N)
- 失敗例　整数のまま渡すと TypeError

[ABC488 B　Abstract](../catalog/notes.md#abc488-b)（平均 O(N)・各文字を一度だけ出力）

[操作表へ戻る](../catalog/python.md)

<a id="py-replace"></a>

## str.replace(old, new)

**文字を置き換える**

```python
s = 'aaa'
print(s.replace('a', 'b', 2), s)
```

実行結果

```text
bba aaa
```

- 引数　元と先の str。第3引数 count 省略で全部
- 戻り値・添字　置換後の str
- 元の値　元の文字列は不変
- 時間　1文字置換 O(L)。空間　O(出力長)
- 失敗例　s[0]='b' はできない。戻り値を使う

[ABC488 C　Swap to Gather 2](../catalog/notes.md#abc488-c)（O(N)・最小交換回数）

[操作表へ戻る](../catalog/python.md)

<a id="py-find"></a>

## str.find(sub) / str.index(sub)

**部分文字列の始まりを探す**

```python
s = 'abca'
print(s.find('z'), s.index('a', 1))
```

実行結果

```text
-1 3
```

- 引数　探す str と任意の start, end。省略で全体
- 戻り値・添字　最初の添字。なければ find は −1、index は ValueError
- 元の値　不変
- 時間　1文字なら O(L)。空間　O(1)（1文字）
- 失敗例　if s.find(x) では先頭の0が偽、不在の−1が真

[ABC488 A　AB](../catalog/notes.md#abc488-a)（O(1)・順に選んでUを作れるか）

[操作表へ戻る](../catalog/python.md)

<a id="py-str"></a>

## str(x)

**数字を文字に変換**

```python
print(str(12) + '3', int('012') + 3)
```

実行結果

```text
123 15
```

- 引数　対象1個。省略で空文字列
- 戻り値・添字　str
- 元の値　不変
- 時間　通常の整数なら O(桁数)。空間　O(桁数)
- 失敗例　文字列比較では '10' < '2'。巨大整数の変換費は別

[ABC487 E　D//v//sible](../contests/ABC487-E.md)（O(A+B+log(pK))・A の倍数で B の倍数でない K 番目の桁数）

[操作表へ戻る](../catalog/python.md)
