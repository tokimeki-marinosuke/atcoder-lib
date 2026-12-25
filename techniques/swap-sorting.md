# 数列の並べ替え・最小交換回数

|条件|使うテンプレート・考え方|
|---|---|
|重複なしの任意の整数を昇順・降順にしたい|[A・辞書＋ソート](#swap-template-a)|
|1〜Nの順列をソートしたい|[C・巡回置換](#swap-template-c)|
|任意の目標配列に変えたい|[D・目的地の逆引き辞書](#swap-template-d)|
|値から現在の添字を知りたい|[逆引き辞書・リスト](inverse-positions.md#current-positions)・[B](#swap-template-b)|
|重複する値の位置を管理したい|[defaultdict(set)](inverse-positions.md#duplicate-positions)|
|重複ありで最小交換回数を求めたい|[値と目的地の対応を別途検討](#swap-limits)|
|隣接する2要素しか交換できない|[転倒数](#swap-limits)|
|交換できる位置の組が限られる|[グラフ・Union-Find](#swap-limits)|

<a id="swap-template-a"></a>

## A・重複なしの整数を昇順にする

```python
n = int(input())
a = list(map(int, input().split()))
target = sorted(a)
pos = {value: i for i, value in enumerate(a)}
swaps = []

for i in range(n):
    if a[i] != target[i]:
        j = pos[target[i]]
        pos[a[j]] = i
        pos[a[i]] = j
        a[i], a[j] = a[j], a[i]
        swaps.append((i + 1, j + 1))

print(len(swaps))
for i, j in swaps:
    print(i, j)
```

入力は `N` と整数列、出力は最小交換回数と1始まりの交換位置の列です。飛び飛びの整数、負数、巨大な整数も扱えます。入力リストは直接更新します。元の列も使うなら先にコピーしてください。

降順は `target = sorted(a, reverse=True)`、任意の目標は `target = B.copy()` に変更します。任意の目標は元の列と同じ相異なる値を1回ずつ含む必要があります。辞書操作を平均定数時間として見積もると、時間は平均 `O(N log N)`、空間は `O(N)` です。

<a id="swap-template-b"></a>

## B・1〜Nの順列を逆引きリストでソートする

```python
n = int(input())
a = list(map(int, input().split()))
pos = [0] * (n + 1)
for i, value in enumerate(a):
    pos[value] = i
swaps = []

for i in range(n):
    if a[i] != i + 1:
        j = pos[i + 1]
        pos[a[j]] = i
        pos[a[i]] = j
        a[i], a[j] = a[j], a[i]
        swaps.append((i + 1, j + 1))

print(len(swaps))
for i, j in swaps:
    print(i, j)
```

入力は `N` と1〜Nの順列、出力はAと同じです。コピー先の入力形式に合わせて先頭2行を変えます。値をそのまま添字に使えるので、長さ `N+1` のリストで全位置を管理でき、時間・空間ともに `O(N)` です。値域が巨大・疎なときは、値域分のメモリが必要になるためAを使います。

<a id="swap-template-c"></a>

## C・1〜Nの順列を巡回置換でソートする

```python
n = int(input())
a = list(map(int, input().split()))
swaps = []

for i in range(n):
    while a[i] != i + 1:
        j = a[i] - 1
        a[i], a[j] = a[j], a[i]
        swaps.append((i + 1, j + 1))

print(len(swaps))
for i, j in swaps:
    print(i, j)
```

入力は `N` と1〜Nの順列、出力はAと同じです。回数だけ要る場合は `swaps` への追加をカウンタの加算に変えます。逆引き用の辞書・リストを作らず、値 `v` を添字 `v-1` に直接送ります。1回の交換で少なくとも1か所が確定し、確定済みの位置には触れないので、全 `while` の合計は最大 `N-1` 回です。時間は `O(N)`、追加空間は記録なしで `O(1)`、記録込みで `O(N)` です。

<a id="swap-template-d"></a>

## D・任意の目標配列へ変換する

```python
n = int(input())
a = list(map(int, input().split()))
target = list(map(int, input().split()))
target_pos = {value: i for i, value in enumerate(target)}
swaps = []

for i in range(n):
    while a[i] != target[i]:
        j = target_pos[a[i]]
        a[i], a[j] = a[j], a[i]
        swaps.append((i + 1, j + 1))

print(len(swaps))
for i, j in swaps:
    print(i, j)
```

入力は `N`、元の列、目標の列の3行です。出力はAと同じです。昇順・降順にしたいときは3行目の読み込みを `sorted(a)` または `sorted(a, reverse=True)` に変えます。両列に同じ相異なる値が必要です。各値の目的地は交換後も変わらないので、`target_pos` の更新は不要です。変換は平均 `O(N)` 時間・`O(N)` 空間で、目標をソートで作る場合は別に `O(N log N)` 時間がかかります。

<a id="swap-limits"></a>

## 共通の適用条件と使い分け

4本とも、任意の2位置を交換できることが前提です。どのコードも、添字 `i` より左を確定してから進みます。確定した位置にある値を取り出す必要はないので、交換相手の `j` は必ず `i` より右です。各ペアは `1 ≤ i < j ≤ N` の順で出力され、行は実際に交換する順に読みます。

- `[2, 3, 1, 1]` や `[2, 1, 1]` は適用外です。同じ値のどの出現をどこに送るかで必要回数が変わります。例えば `[2,1,1]` では、同値を出現順に対応させると2回でも、両端を交換すれば1回です。重複を含む一般の最小交換回数はNP困難ですが、2種類の値だけなら、目標と異なる位置を対にして交換するだけで最小です。[重複を含む任意交換の研究](https://epubs.siam.org/doi/10.1137/080712969)
- 隣接交換で昇順にするときは転倒数が最小回数です。隣接交換で転倒数は高々1しか減りません。
- 交換可能な位置の組が固定されているなら、組を辺にしたグラフを考えます。移動先が同じ連結成分かは [Union-Find](../algorithms/union-find.md) で調べられます。成分の情報だけでは最小交換回数は決まりません。

## 基本操作

[値から添字を逆引きする・swap と同時に位置を更新する](inverse-positions.md#current-positions)では、辞書の内包表記と展開版、逆引きリスト、重複の位置管理を確認できます。

<a id="swap-cycles"></a>

## 巡回置換と最小交換回数

各位置から「今ある値の目的地」へ矢印を引きます。値が相異なり、目標に同じ値が1回ずつ現れるので、各位置に入る矢印も出る矢印も1本です。この順列は、交わらないサイクルへの分解（cycle decomposition）ができます。

`[3, 1, 4, 2]` を昇順にする場合、1始まりの矢印は `1 → 3 → 4 → 2 → 1`。Cでは位置1の値をその目的地へ送る操作を繰り返します。

```text
[3, 1, 4, 2]
[4, 1, 3, 2]  (1, 3)
[2, 1, 3, 4]  (1, 4)
[1, 2, 3, 4]  (1, 2)
```

長さ `k` のサイクルは、1回の交換で1か所を確定しながら `k-1` 回で解消できます。任意の1回の交換は、同じサイクルを2つに分けるか、異なる2つのサイクルを1つに結合します。1回でサイクル数は高々1しか増えないので、初期のサイクル数を `c`、整列後を `N` とすると、少なくとも `N-c` 回必要です。A・Bは欲しい値を現在位置から取り寄せ、C・Dは現在の値を目的地へ送ります。いずれもサイクルから確定位置を切り離すので、この下限に達します。最初から正しい位置にある値も長さ1のサイクルに数えます。

[ABC350 C - Sort の学習記録](../contests/ABC350-C.md) · [困りごと索引](../problem-solving-index.md#search-and-choice) · [トップ](../README.md)
