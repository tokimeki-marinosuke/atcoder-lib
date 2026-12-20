# paizaの森　タスクスケジューリング

**終了時刻を含む仕事なら、次の開始は直前の終了より大きい必要がある。**

[例題](#work) · [計算量](#proof) · [過去問](../catalog/problems.md) · [困りごと索引](../problem-solving-index.md#ranges-and-updates)

[出典・paiza ランクB相当](https://paiza.jp/works/mondai/forest_contest_008/forest_contest_008__task_scheduling)。両端を含む仕事の時間割から、重ならずに参加できる仕事の最大数を求める。以下は比較用の自作例。提出・参加記録は扱わない。

<a id="work"></a>

## 例題　終わった瞬間に次へ行けるか

`[1,3], [3,4], [4,6]` なら、1番と3番で2件。2番の開始3は1番の仕事中。半開区間なら3件とも取れる。

```python
jobs = [(4, 6), (1, 3), (3, 4)]
last = None
count = 0
for s, t in sorted(jobs, key=lambda job: job[1]):
    if last is None or s > last:
        count += 1
        last = t
print(count)  # 2
```

<a id="proof"></a>

## 計算量と正しさ

最適な時間割の最初の仕事を、最も早く終わる仕事に取り替える。終了が遅くならないので次の開始が終了より後という条件は保たれる。残りにも繰り返せる。N 件の準備は終了順ソート O(N log N)、選択判定 O(1) を N 回。合計 O(N log N)、コピーとソートの補助 O(N)、入力込み O(N)。報酬の合計を最大化するなら、短い2件の報酬が各1、重なる長い1件の報酬が10という反例がある。

|次に読む|時間|変わる条件|
|---|---|---|
|[半開区間の貪欲法](../learning-notes/04_greedy.md)|O(N log N)|個数最大は同じ。開始 ≥ 終了でよい|
|[ABC489 C](ABC489-C.md)|O((N+Q) log N)|固定の予約と重ならない部屋数を Q 回聞く|
|[区間マージ](../techniques/interval-merging.md)|O(N log N)|全部の仕事が覆う時間の長さ|
