# 二択から組み立てる動的計画法

[基本から](#jump) · [例題](#table) · [計算量と制約](#scale) · [失敗例](#bag) · [関連問題](../contests/ABC240-C.md) · [困りごと索引](../problem-solving-index.md#graphs-and-states)

**同じ段階、同じ状態から先の選択が同じなら、そこまでの情報を一つにまとめる。** 以下の数値例は教材用の自作。N は手数・品数、X は非負の目標。空間は入力を除く。選択肢を保存する場合は O(N) を足す。通り数などの演算は通常の整数サイズで見積もる。

<a id="jump"></a>

## まず枝を描く　ちょうど X に着けるか

[ABC240 C](../contests/ABC240-C.md) 型。毎回必ずどちらかへ進む。`(2,4),(1,3)` で X=5。選び方を順に描く。

```text
0 ┬─ 2 ┬─ 3
  │    └─ 5  (2+3)
  └─ 4 ┬─ 5  (4+1)
       └─ 7
```

到達位置は `{0} → {2,4} → {3,5,7}`。5から先の行き先は手数と位置だけで決まる。可否なら2本を1個の真に、経路数なら2通りにまとめる。全列挙の葉は 2^N 個。移動が非負なら7から5へ戻れないので表では省く。配列は添字0〜X、長さ X+1 で十分。書く前に上限を見るので X+100 は不要。

<a id="table"></a>

## 表の意味を決める　配るDPともらうDP

`d[i][p]` は i 回終えた直後に p にいられるか。0回なら0だけ真。行 i からは各選択を次の行へ**配る**。逆に次の行の位置 y が、前の行の `y-a` と `y-b` から**もらう**と見てもよい。

|手数＼位置|0|1|2|3|4|5|
|---|---|---|---|---|---|---|
|0|○|−|−|−|−|−|
|1|−|−|○|−|○|−|
|2|−|−|−|○|−|○|

```python
choices, x = [(2, 4), (1, 3)], 5
d = [[False] * (x+1) for _ in range(len(choices)+1)]
d[0][0] = True
for i, (a, b) in enumerate(choices):
    for y in range(x+1):
        d[i+1][y] = (y >= a and d[i][y-a]) or (y >= b and d[i][y-b])
print(d[-1][x])  # True
```

時間・空間 O(NX)。負の添字は末尾に回るので引く前に検査する。直前の1行しか使わないから、読み元と書き先の2行にできる。

```python
def reachable(choices, x):
    dp = [False] * (x + 1)
    dp[0] = True
    for a, b in choices:
        nxt = [False] * (x + 1)
        for pos, ok in enumerate(dp):
            if not ok:
                continue
            for step in (a, b):
                if pos + step <= x:
                    nxt[pos + step] = True
        dp = nxt
    return dp[x]


print(reachable([(2, 4), (1, 3)], 5))  # True
```

時間 O(N(X+1))、補助 O(X+1)。X が正なら O(NX)、O(X)。`dp = nxt` を内側に置くと、添字で dp を読む実装では未処理の前の行を失い、同じ手で作った位置を再利用し得る。上の enumerate 自体は開始時のリストを保持するが、行の交換は一段終わってからが安全。

**練習**　`(2,4),(4,6)` で X=4。最初の4を残してよいか。**答え**　必ずもう1回進むので不可。2からでも両方超え、次の行は全て偽。逆に `(7,7),(-2,-2)` なら5に着く。負の移動では上限で切る前提が崩れる。

<a id="ways"></a>

## 「何通り」に変える

`d[p]` はその位置までの選び方の数。起点1、他0。次の行に加算し、最後の d[X] を読む。時間 O(NX)、2行 O(X)。

```python
d = [1] + [0] * 5
for pair in [(2, 4), (1, 3)]:
    nxt = [0] * 6
    for p, ways in enumerate(d):
        for v in pair:
            if p+v <= 5:
                nxt[p+v] += ways
    d = nxt
print(d[5])  # 2
```

**練習**　`(2,2)` で2へ行くのは何通り？ **答え**　札を区別すれば2通り。移動量だけなら `set(pair)` にして1通り。bool だと区別できない。[LOVEの位置の選び方](../contests/paiza-B185.md)も経路を足す。

<a id="minimum"></a>

## 「最小費用」に変える

`d[p]` は今の手数で p に着く最小費用。未到達を無限大、起点を0にする。各手の (距離,費用) を試し次の行へ小さい方を残す。時間 O(NX)、2行 O(X)。

```python
inf = float('inf')
d = [0] + [inf] * 5
for pair in [[(2, 8), (4, 1)], [(1, 3), (3, 2)]]:
    nxt = [inf] * 6
    for p, cost in enumerate(d):
        for v, c in pair:
            if p+v <= 5:
                nxt[p+v] = min(nxt[p+v], cost+c)
    d = nxt
print(-1 if d[5] == inf else d[5])  # 4
```

**練習**　目標1なら？ **答え**　到達不能で −1。全マス0で始めると架空の無料経路ができる。[最小枚数を求める練習](../catalog/notes.md#abc099-c)。

<a id="skip"></a>

## 「選ばなくてもよい」に変える　部分和

`d[p]` は処理済みの品の一部で和 p が作れるか。起点だけ真。前の行をコピーすれば不採用も残る。各品を一度だけ選ぶ。時間 O(NX)、2行 O(X)。

```python
d = [True] + [False] * 5
for v in [2, 3, 4]:
    nxt = d.copy()
    for p in range(6-v):
        nxt[p+v] |= d[p]
    d = nxt
print(d[5])  # True
```

**練習**　最後の4が必須なら？ **答え**　残り1を作れず偽。必須の二択で無条件にコピーすると不正なスキップになる。

<a id="bag"></a>

## 「最大価値」に変える　0/1と無制限

`d[i][w]` は i 品までで重さ w **以下**の最大価値。容量 W、重さは正。空を許すので最初は全て0。品を捨てる場合と使う場合を比較し、最後の行の W を読む。時間・空間 O(NW)。

```python
items, W = [(2, 3), (3, 4)], 4
d = [[0] * (W+1) for _ in range(len(items)+1)]
for i, (weight, value) in enumerate(items):
    for w in range(W+1):
        d[i+1][w] = d[i][w]
        if w >= weight:
            d[i+1][w] = max(d[i+1][w], d[i][w-weight]+value)
print(d[-1][W])  # 4
```

同じ品を1回なら容量の降順で前の行を守る。何度でも使えるなら昇順で今の行の結果も使う。圧縮後も時間 O(NW)、空間 O(W)。

```python
for many in (False, True):
    d = [0] * 5
    for weight, value in [(2, 3), (3, 4)]:
        order = range(weight, 5) if many else range(4, weight-1, -1)
        for w in order:
            d[w] = max(d[w], d[w-weight]+value)
    print(d[4])  # 4、6
```

**練習**　重さ2・価値3の1個だけで容量4なら？ **答え**　降順は3、昇順は2個使って6。「ちょうど4」で1個までなら不可能。`[0] + [float('-inf')]*W` で区別する。重さ0で価値が正の無制限モデルは上限がない。

<a id="value"></a>

## 容量が大きいとき　価値合計を軸にする

`d[v]` は価値ちょうど v に必要な最小重量。非負整数価値の総和 V。起点0、他は無限大。1個までなので価値を降順にし、容量以下で実現できる最大 v を読む。

```python
items, W = [(7, 2), (6, 3), (4, 2)], 10
V = sum(v for w, v in items)
d = [0] + [float('inf')] * V
for w, v in items:
    for t in range(V, v-1, -1):
        d[t] = min(d[t], d[t-v]+w)
print(max(t for t, w in enumerate(d) if w <= W))  # 5
```

**練習**　W=10⁹、N=200、V=20,000 なら？ **答え**　容量の表は約2千億状態。価値の表なら約400万状態、各2候補 O(NV)、1行 O(V)。価値合計まで巨大ならこの軸も使えない。

<a id="last"></a>

## 「直前と同じ行動は禁止」に変える

`d[last]` は今日 last を選んで終わる最高得点。初日は各得点、翌日は違う前日の行動から最大を受け取る。最後に最大を取る。行動 A 種なら O(NA²)、2行 O(A)。入力保持は O(NA)。

```python
d = [8, 7]
for scores in [[10, 1]]:
    d = [s + max(v for j, v in enumerate(d) if j != i)
         for i, s in enumerate(scores)]
print(max(d))  # 17
```

**練習**　初日の最大8だけ残せるか？ **答え**　7→10が最良。行動が1種類しかなければ2日目が不可能で、空の max に注意。

<a id="parent"></a>

## 「選び方も出す」に変える

`parent[i][p]` は i 回で p に着いた1本の直前の位置。起点0を登録し、次の行へ配るときに記録。最後の X から差を逆順に読む。時間・空間 O(NX)。履歴を残すため2行には縮められない。

```python
choices, x = [(2, 4), (1, 3)], 5
parent = [[None]*(x+1) for _ in range(len(choices)+1)]
parent[0][0] = 0
for i, pair in enumerate(choices):
    for p, prev in enumerate(parent[i]):
        if prev is not None:
            for v in pair:
                if p+v <= x:
                    parent[i+1][p+v] = p
route = []
if parent[-1][x] is not None:
    for row in parent[:0:-1]:
        route.append(x-row[x])
        x = row[x]
    print(route[::-1])  # [4, 1]
else:
    print("No")
```

**練習**　2+3 は失敗か？ **答え**　同じく正しい。上書きで最後の1本を採用した。全経路は復元できない。

<a id="memo"></a>

## 必要な状態だけ計算　メモ化再帰

`f(i,p)` は i 手後の p から最後に5へ行けるか。終端の一致が基底。次の手を再帰し、戻り値を保存する。答えは `f(0,0)`。高々 O(NX) 状態、各2遷移。平均時間・空間 O(NX)、再帰の深さ O(N)。

```python
from functools import cache

choices = [(2, 4), (1, 3)]

@cache
def f(i, p):
    if i == len(choices):
        return p == 5
    return any(f(i+1, p+v) for v in choices[i] if p+v <= 5)

print(f(0, 0))  # True
```

**練習**　手数が20万でも安全か？ **答え**　再帰が深すぎる。反復へ。循環する状態を cache だけで止めることもできない。

<a id="grid"></a>

## グリッドDP

`d[r][c]` は左上から右か下に進む経路数。左上だけ1、行・列を昇順に、上と左からもらう。右下が答え。時間・空間 O(HW)。

```python
d = [[0]*3 for _ in range(2)]
d[0][0] = 1
for i in range(2):
    for j in range(3):
        if i:
            d[i][j] += d[i-1][j]
        if j:
            d[i][j] += d[i][j-1]
print(d[-1][-1])  # 3
```

**練習**　左へ戻れるなら？ **答え**　まだ計算していない右隣にも依存する。最短距離なら [BFS](../algorithms/dfs-bfs-patterns.md#path)。

<a id="string"></a>

## 文字列DP　最長共通部分列

`d[i][j]` は長さ i と j の接頭辞から順番を保って選べる共通部分列の最長長。空なら0。短い順に末尾が同じなら両方縮めて1足し、違えば片方を捨てた最大。右下を読む。長さ N,M で時間・空間 O(NM)。

```python
a, b = "abc", "ac"
d = [[0]*(len(b)+1) for _ in range(len(a)+1)]
for i, x in enumerate(a, 1):
    for j, y in enumerate(b, 1):
        d[i][j] = d[i-1][j-1]+1 if x == y else max(d[i-1][j], d[i][j-1])
print(d[-1][-1])  # 2
```

**練習**　連続を要求したら？ **答え**　ac は飛び飛び。最長は1。各末尾で終わる長さを持ち、不一致なら0へ戻す。

<a id="interval"></a>

## 区間DP　隣同士を足す費用

`d[l][r]` は半開区間を一塊にする最小費用。1個なら0。短い区間から最後の境界 k を全て試し、左右の費用に合計重量を足す。時間 O(N³)、空間 O(N²)。

```python
from itertools import accumulate

a = [3, 1, 2]
s = list(accumulate(a, initial=0))
n = len(a)
d = [[0]*(n+1) for _ in range(n+1)]
for width in range(2, n+1):
    for l in range(n-width+1):
        r = l+width
        d[l][r] = min(d[l][k]+d[k][r] for k in range(l+1, r)) + s[r]-s[l]
print(d[0][n])  # 9
```

**練習**　左から結合すると？ **答え**　4+6=10。右からなら3+6=9。隣接制約がなくなると連続区間への分割を仮定できない。[一般入力での実装](03_dp.md#interval-dp)。

<a id="bit"></a>

## bit DP　訪問集合と最後の点

`d[mask][i]` は0から出発し、集合 mask の各点をちょうど一度通り i で終わる最小距離。始点だけ0。未訪問へ1点増やすと mask は増えるので昇順。全点の行の最小が答え。O(N·2^N) 状態、各最大 N 遷移で時間 O(N²·2^N)、空間 O(N·2^N)。

```python
w = [[0, 2, 7], [2, 0, 3], [7, 3, 0]]
n = len(w)
d = [[float('inf')]*n for _ in range(1 << n)]
d[1][0] = 0
for mask in range(1, 1 << n):
    for i in range(n):
        for j in range(n):
            if not mask >> j & 1:
                t = mask | (1 << j)
                d[t][j] = min(d[t][j], d[mask][i]+w[i][j])
print(min(d[-1]))  # 5
```

**練習**　0に戻るなら？ **答え**　最後に各 i の帰路を足してから最小を選ぶ。N=40では集合だけでも約1兆で表は持てない。

<a id="scale"></a>

## 数字だけを変えて判断する

|制約|状態と遷移|保持と破綻条件|
|---|---|---|
|N=15、X=10⁹|二択の葉32,768、内部は各2枝。和を持つDFSなら O(2^N)|表なし、深さ15。X+1 個の配列を作らない|
|N=100、X=10⁴|約100万位置 × 2遷移|2行。全経路の復元には不足|
|N=40、X=10¹²|独立な和なら20手ずつ約105万の葉。片側を集合に入れ、他方の各和 s で X−s を平均 O(1) 検索|片側1集合。両半分をまたぐ順序制約があれば単純な和で照合できない|
|N=200、容量10⁹、価値合計2万|価値軸の約400万状態 × 2候補|降順1行。価値の合計にも比例する|
|到達数が各段 Sᵢ|集合・辞書で各2遷移、平均 O(Σ Sᵢ)|新旧2集合。2のべき乗の採否なら異なる和が倍増|

例えば64ビット環境で参照1個を8バイトと仮定すると、100万要素のリストの参照だけで約8 MB。別々の整数本体や集合の空き領域も加わる。実際のサイズは処理系で異なる。[制約計算欄](cost.md)で規模を比べる。
