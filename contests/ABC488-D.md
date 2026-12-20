# ABC488 D　Moving Rooms

**全員が同じ時刻に動く。いったん同じ部屋に集まった2人は、その後も一緒に動く。**

[基本から](#move) · [例題と計算量](#jump) · [関連問題](#compare) · [過去問](../catalog/problems.md) · [困りごと索引](../problem-solving-index.md#graphs-and-states)

[公式問題](https://atcoder.jp/contests/abc488/tasks/abc488_d)。最初は N 室に1人ずつ。部屋 i の全員が一斉に Pᵢ へ移動する。いつか同じ場所になる2人の組はいくつか。`2 ≤ N ≤ 200,000`。移動先は自分の部屋でもよい。

<a id="move"></a>

## 基本から　全員をリストで動かす

既存の試行の目印は `array2[j-1].extend(array[i])` と `n*(n-1)//2`。次の時刻用に空の部屋を作る。append だと人の列が入れ子になる。入ってきた人を同じターンにもう一度動かしてもいけない。

```python
P = [2, 3, 2, 3]
N = len(P)
array = [[i + 1] for i in range(N)]
for _ in range(N):
    array2 = [[] for _ in range(N)]
    for i, j in enumerate(P):
        array2[j-1].extend(array[i])
    array = array2
print(sum(len(r) * (len(r) - 1) // 2 for r in array))  # 2
```

各人の行き先が一つなので、N 歩で N+1 個の位置に必ず重複が生じ、全員が既に閉路上にいる。閉路上の移動は各閉路内の置換だから、別々の部屋なら以後も別々。従って N 歩目に同室の組を数えれば十分。毎回 N 人を移す実装は O(N²)。

<a id="jump"></a>

## 例題　N 回後だけを計算する

`[2,3,2,3]` なら1歩後、部屋2に1と3、部屋3に2と4。2と3はずっとぐるぐる回るが、同時には会わない。最終人数2人の部屋が2つで計2組。

```python
import sys

input = sys.stdin.readline


def main():
    n = int(input())
    jump = [p - 1 for p in map(int, input().split())]
    pos = list(range(n))
    k = n
    while k:
        if k & 1:
            pos = [jump[x] for x in pos]
        jump = [jump[x] for x in jump]
        k >>= 1
    count = [0] * n
    for x in pos:
        count[x] += 1
    print(sum(m * (m - 1) // 2 for m in count))


if __name__ == "__main__":
    main()
```

初めは1歩、同じ移動を2回合成して2歩、4歩と倍にする。N の立っているビットの分だけ pos を移せば合計 N 歩。準備 O(N)、1段 O(N) × O(log N) 段、集計 O(N)。合計 O(N log N)。同時に持つ段数は定数なので補助・入力込みとも O(N)。同室 m 人から選ぶときは、順序を区別しないので2で割る。

<a id="compare"></a>

## 関連問題　行き先が一つの関数グラフ

|次に読む|時間|見るもの|
|---|---|---|
|[ABC489 D・交換](ABC489-D.md)|O(N)|閉路上の人数。合流した組数とは別|
|[ダブリング](../algorithms/tree-and-doubling.md)|準備 O(N log(K+2))|K 歩の問い合わせに使う表を全段残す|
|[extend](../python/lists.md#py-extend)|償却 O(M)|M 人を平らに追加|
