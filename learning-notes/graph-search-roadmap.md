# DFS・BFS実践コース：初見の問題から状態を設計する

[基本から](#lesson-start) · [例題](#lesson-example) · [解法一覧](../catalog/methods.md) · [Python](../catalog/python.md) · [困りごと索引](../problem-solving-index.md)

目標はテンプレートを暗記することではなく、**問題文から頂点・辺・状態を決めて実装できること**です。各コードは1つずつ保存して単独実行できます。変更前後のdiffは比較用で、そのまま実行するコードではありません。

<a id="lesson-start"></a>

## 学習する順番

|順|教材|読み終えたときにできること|時間の目安|
|---|---|---|---|
|1|[基礎：BFS・DFS](05_graph.md)|キュー、スタック、再帰の呼び出しと復帰を手で追う|O(V+E)|
|2|[問題文からグラフへ](../algorithms/dfs-bfs-modeling.md)|状態・1回の遷移・訪問のキー・目的を文章にする|道 O(V+E)・迷路 O(HW)|
|3|[実践1〜5](../algorithms/dfs-bfs-patterns.md)|到達、全成分、グリッド、経路復元、複数始点を実装する|O(V+E)・迷路 O(HW)|
|4|[コード変形帳](../algorithms/dfs-bfs-transformations.md)|何の配列・初期化・登録行を変えるか説明する|O(V+E)・迷路 O(HW)|
|5|[状態BFS・0-1 BFS](../algorithms/dfs-bfs-states.md)|鍵・向きまで状態へ入れ、コスト0/1を扱う|O(HW)・0/1辺 O(V+E)|
|6|[DFSの発展](../algorithms/dfs-bfs-advanced.md)|部分木、閉路、全探索、二部判定で印の意味を使い分ける|木 O(N)・全探索は最悪 O(V·V!)|
|7|[二部マッチング](../algorithms/bipartite-matching.md)|普通の探索から、増加道でペアを組み替える探索へ進む|基本 O(V(E+1))|
|8|[paiza S082](../contests/paiza-S082.md)|グリッドを二部グラフへ変え、反復Hopcroft–Karpで大規模入力を処理する|O(HW√(HW))|

[既存のグラフの典型](../algorithms/graph-patterns.md)はトポロジカルソート・全点対距離・最小全域木を扱います。このコースと基礎を共有し、同じ長い実装を複製せず必要な章からリンクします。

```mermaid
flowchart LR
    A["問題文を読む"] --> B["状態と遷移を紙に書く"]
    B --> C["目的・コストから手法を選ぶ"]
    C --> D["変える行を決めて実装"]
    D --> E["小例を追跡し愚直解と比較"]
```

## 初見の問題用メモ

```text
状態（頂点）:
1回の操作（辺）:
向き・コスト:
訪問済みのキー:
目的（到達／距離／経路／成分／最大割当）:
最大の状態数・辺数:
使う手法と、基本コードから変える行:
```

「グリッドだからBFS」と即決せず、目的を見ます。グリッドでも、最短歩数はBFS、方向変更の最小化は状態＋0-1 BFS、タイルの最大配置は最大マッチングです。

<a id="lesson-example"></a>

## 理解確認：自作演習のLevel 1〜5

以下はこの教材用の自作問題であり、AtCoderの公式問題として紹介しているものではありません。各章にも対応する演習があります。先に答えを開かず、状態・辺・探索順をメモしてから進めてください。

<a id="drill-graph-search-roadmap-bfs"></a>

**Level 1：0–1–2と0–3のグラフを始点0から探索する。BFSのキューとDFSのスタックを各操作後に書く。**

<details markdown="1">
<summary>ヒント</summary>

隣接リストは0に[1,3]が入り、キューは左から、スタックは右から取り出すとします。

</details>

<details markdown="1">
<summary>解説・確認する答え</summary>

BFSは[0]→[1,3]→[3,2]→[2]→[]。頂点だけを積む到達DFSは[0]→[1,3]→[1]→[2]→[]。距離が必要ならFIFOの層順を使います。

</details>

<a id="drill-graph-search-roadmap-grid"></a>

**Level 2：盤面「..# / #.# / #..」の空きマスのグループ数を求める。**

<details markdown="1">
<summary>ヒント</summary>

上下左右の空きマスを辺にし、未訪問マスから探索を始めた回数を数えます。

</details>

<details markdown="1">
<summary>解説・確認する答え</summary>

1グループです。斜め移動を足さなくても(0,1)→(1,1)→(2,1)とつながり、他の空きも接続しています。

</details>

<a id="drill-graph-search-roadmap-key-state"></a>

**Level 3：盤面a.SAGで、SからGへの最短歩数を求める。鍵aを取るまで扉Aを通れない。**

<details markdown="1">
<summary>ヒント</summary>

同じSでも、鍵を持つ前後で別の状態として扱います。

</details>

<details markdown="1">
<summary>解説・確認する答え</summary>

6歩。状態は(r,c,key)、1回の移動はコスト1。座標だけを訪問済みにすると帰路を失います。

</details>

<a id="drill-graph-search-roadmap-matching"></a>

**Level 4：左0は右0,1を選べる。左1は右0だけを選べる。左0→右0を先に決めた後で最大何組にできる？**

<details markdown="1">
<summary>ヒント</summary>

いま埋まった右0の相手を、別の右へ移せないでしょうか。

</details>

<details markdown="1">
<summary>解説・確認する答え</summary>

2組。左1→右0→左0→右1という増加道で組み替えます。連結しているかだけでは求まりません。

</details>

<a id="drill-graph-search-roadmap-direction"></a>

**Level 5：同じ迷路で、(a)歩数最小、(b)曲がる回数最小、(c)隣接空きマスの重複なしペア数最大を別々に求める。どの状態・手法を選ぶ？**

<details markdown="1">
<summary>ヒント</summary>

場所が同じでも、目的が違えば状態や辺の意味が変わります。

</details>

<details markdown="1">
<summary>解説・確認する答え</summary>

(a)座標と通常BFS。(b)座標＋方向、直進0・方向変更1なら0-1 BFS。(c)空きマスを市松模様で左右へ分けて二部最大マッチング。単純な到達BFSではペア数は決まりません。

</details>

## 実装・検証の習慣

- 入力例の最終出力だけでなく、キュー／スタック／dist／ペアの途中を紙に書く。
- 最小入力、孤立した頂点、壁で分断、同じ位置の別状態、奇閉路を試す。
- 小グラフでは全探索や別の参照解と比較し、速いアルゴリズムの答えを確認する。
- 再帰の深さと全探索の状態数は別々に見積もる。再帰上限を上げても計算量は改善しない。
- コードを直したときは、配列の次元だけでなく初期化・遷移・登録・終了条件も確認する。

教材のPythonコードは[自動テスト](../tests/test_graph_search_course.py)で読み取って実行します。リポジトリ直下で `python3 -m unittest discover -s tests -v` を実行してください。基本例に加え、小盤面の全列挙、参照解との比較、最大盤面、長い増加道を検証します。

[困りごと索引へ](../problem-solving-index.md)・[READMEへ](../README.md)
