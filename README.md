# AtCoderLib　過去問・Python・解法を探す

<a id="atcoder-lib"></a>

<!-- local:start -->

VS Code では `Ctrl+Shift+F` で `会議`、`489C`、`辞書`、`bisect_right`、`ぐるぐる` を検索。対象を `catalog/*.md` に絞ると一覧から開けます。

<!-- local:end -->

<!-- home:start -->

|入口|ここで分かること|
|---|---|
|[過去問を探す](catalog/problems.md)|番号・題材・記憶で探す。ABC489 C、会議、部屋の移動|
|[Pythonの書き方](catalog/python.md)|引数・戻り値・最小例。辞書に追加、bisect_right、extend|
|[計算量から探す](learning-notes/cost.md)|N と Q の総回数、前処理、1回あたりの費用|
|[問題文から考える](problem-solving-index.md)|「以下の個数」「予約」「ちょうどX」を最初の式にする|
|[解法名から探す](catalog/methods.md)|BFS、DP、二分探索の基本形と使い分け|
|[コンテストを振り返る](catalog/reviews.md)|ABC489、境界ミス、焦って手が止まったときの一手|
|[基本から練習する](learning-notes/basics.md)|配列から頻度、全探索からDPへ条件を変える|
|[WA・TLE・REを直す](learning-notes/debug.md)|添字、初期化、二重ループの最小反例|

<!-- home:end -->

<!-- catalog:start -->

## 最近追加した問題

|名前|時間計算量|主な内容|次に読む|
|---|---|---|---|
|[ABC489 C　Meeting Room Reservation](contests/ABC489-C.md)|全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)|会議中ずっと空いている部屋の数|[予約の重なり](learning-notes/basics.md#interval)|
|[ABC489 D　Christmas Wish Exchange](contests/ABC489-D.md)|全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)|希望どおり交換できる最大人数|[関数グラフ](learning-notes/basics.md#move)|
|[ABC488 D　Moving Rooms](contests/ABC488-D.md)|全員のリストを移す O(N²) → 関数グラフ・ダブリング O(N log N)|いつか同じ場所に集まる組数|[関数グラフ](learning-notes/basics.md#move)|
|[paizaの森 B相当　タスクスケジューリング](contests/paiza-scheduling.md)|O(N log N)|重ならない仕事の最大件数|[区間貪欲・交換法](learning-notes/04_greedy.md)|

## よく引くPython

|名前|時間計算量|主な内容|次に読む|
|---|---|---|---|
|[`dict.get(key, default)`](python/dict.md#py-get)|平均 O(1)|キーがないときだけ既定値を返す|[種類ごとの数](learning-notes/basics.md#frequency)|
|[`bisect_right(a, x)`](python/bisect.md#py-bisect-right)|O(log N)|同じ値を通過して x 以下の個数を得る|[ABC489 C　Meeting Room Reservation](contests/ABC489-C.md)|
|[`list.extend(values)`](python/lists.md#py-extend)|償却 O(M)|配列をまとめる。末尾に中身を順に足す|[ABC488 D　Moving Rooms](contests/ABC488-D.md)|

## 制約から試す基本形

|名前|時間計算量|主な内容|次に読む|
|---|---|---|---|
|[条件を満たす数](learning-notes/basics.md#count)|O(N)|何個か聞かれたら1回走査|[`sum(a, start=0)`](python/numbers.md#py-sum)|
|[2人を選ぶ](learning-notes/basics.md#pairs)|O(N²) → 平均 O(N)|和がXの異なる添字を過去の頻度で数える|[`dict.get(key, default)`](python/dict.md#py-get)|
|[ABC240 C　Jumping Takahashi](contests/ABC240-C.md)|二択の列挙 O(2^N) → 集合で到達位置だけ保持 平均 O(Σ 到達数) → 到達可能性DP O(NX)|ちょうどXに着けるか|[二択から作るDP](learning-notes/dp-practice.md#jump)|
|[二択から作るDP](learning-notes/dp-practice.md#jump)|O(NX)|ジャンプでちょうどX。次の配列へ更新する|[ABC240 C　Jumping Takahashi](contests/ABC240-C.md)|

## 大会別振り返り

|名前|時間計算量|主な内容|次に読む|
|---|---|---|---|
|[ABC489　振り返り](contests/ABC489.md)|ABC489 C O(N log N + Q log N)、ABC489 D O(N)|本番での気づき・順位表を見て戻ったCとDの次の一手|[ABC489 C　Meeting Room Reservation](contests/ABC489-C.md)|
|[ABC487　振り返り](catalog/reviews.md#abc487-review)|ABC487 B O(1)（最大8枚）、ABC487 C O(N²)、ABC487 E O(A+B+log(pK))|終了判定、偶奇、余りの周期を別々に復習|[ABC487 B　D/vided by 2](contests/ABC487-B.md)|

<!-- catalog:end -->

[解答を見ずに再挑戦](learning-notes/retry.md) · [制約を変えてDPを練習](learning-notes/dp-practice.md) · [旧教材の対応表](catalog/migration.md)

## 技術名が分からないとき：困りごとから探す

[困りごと索引](problem-solving-index.md)で、**問題の言葉 → 最初に試すこと → 具体的な教材**をたどれます。

|今、何に困っている？|索引の入口|時間の目安|
|---|---|---|
|1個動かすとどこが変わる？ AをBにできる？|[操作・不一致区間・中央の確認](problem-solving-index.md#operation-and-comparison)|O(N)|
|同じ結果を何度も数えてしまう|[重複除去・代表・正規化](problem-solving-index.md#counting-and-duplicates)|平均 O(N)|
|区間を何度も調べる・まとめて更新したい|[区間・範囲・更新](problem-solving-index.md#ranges-and-updates)|O(N+Q)|
|候補をどう絞る？ 正しいか、間に合うか不安|[候補の選択](problem-solving-index.md#search-and-choice)・[検証と計算量](problem-solving-index.md#complexity-and-correctness)|ペア O(N²)|

## 問題を解くときの入口

[AtCoder・競技プログラミングの頻出技術 早見表](algorithms/common-techniques.md)に、問題の特徴から使う技術を選ぶ表と学習順序をまとめています。まず制約・更新の有無・単調性などを確認し、各解説へ進んでください。

**茶色から緑色を目指す方へ：** [基礎4項目と組み合わせの学習順](learning-notes/brown-to-green.md)を用意しています。[連想配列](techniques/hash-maps-and-sets.md) → [座標圧縮](techniques/coordinate-compression.md) → [累積和](techniques/prefix-sums-and-imos.md) → [二分探索](learning-notes/02_binary_search.md)の順に、使い分けと境界条件を確認できます。

## DFS・BFSを実践で使う

[DFS・BFS実践コースの学習順](learning-notes/graph-search-roadmap.md)から、「何を頂点・辺・状態にするか」を考え、基本コードを問題に合わせて変形する練習ができます。

|段階|資料|時間の目安|
|---|---|---|
|仕組みとモデル化|[基礎](learning-notes/05_graph.md) → [問題文からグラフへ](algorithms/dfs-bfs-modeling.md)|O(V+E)|
|目的に合わせて変更|[到達・成分・グリッド・経路・複数始点](algorithms/dfs-bfs-patterns.md)・[変更行の比較](algorithms/dfs-bfs-transformations.md)|O(V+E)|
|状態と探索の発展|[鍵・向き・0-1 BFS](algorithms/dfs-bfs-states.md)・[木・閉路・全探索・二部判定](algorithms/dfs-bfs-advanced.md)|状態探索 O(HW)、木 O(N)|
|探索を割当に使う|[二部マッチング](algorithms/bipartite-matching.md) → [paiza S082のタイル敷き詰め](contests/paiza-S082.md)|O(HW√(HW))|

## 図から読む

各解説の冒頭の「図でつかむ」で、**何をしたいか → 何を変えるか → 何が得られるか**を確認できます。図の具体例を見てから、本文の成立条件・計算量・実装へ進んでください。図はGitHub標準のMermaid表示に対応し、値や操作も文字で併記しています。

|つかみたいイメージ|図のある資料|時間の目安|
|---|---|---|
|問題の特徴から手法を選ぶ|[技術の入口マップ](algorithms/common-techniques.md)|走査 O(N)、整列 O(N log N)|
|区間の両端だけを変える|[いもす法](techniques/prefix-sums-and-imos.md)|O(N+Q)|
|窓を伸ばして、条件違反を取り除く|[しゃくとり](techniques/sliding-window-and-counting.md)|平均 O(N)|
|更新した葉から根まで値を直す|[セグメント木](algorithms/segment-tree.md)|各 O(log N)|
|小さい問題の答えを足して次へ進む|[階段DP](learning-notes/03_dp.md)|O(N)|
|辞退者の票だけ動かして戻す|[ABC483 C](contests/ABC483-C.md)|O(N+M)|

## 目的と資料の使い方

AtCoderで学んだアルゴリズムや、解けなかった問題から得た考え方を蓄積する、自分用のPython 3参考書です。問題固有の記録と再利用できる知識を分け、相互リンクで復習できるようにします。既存の[学習ノート総目次](learning-notes/README.md)も利用できます。

## アルゴリズム一覧

|資料|主な内容|時間の目安|
|---|---|---|
|[ソート](algorithms/sorting.md)|sort・sorted・key・複数条件の順位|O(N log N)|
|[動的計画法](algorithms/dynamic-programming.md)|状態・初期条件・遷移・フィボナッチ・ナップサック|数列 O(N)・容量 W で O(NW)|
|[計算量](algorithms/complexity.md)|NとMの違い・二重ループの総処理回数|票の総和 O(N+M)|
|[セグメント木](algorithms/segment-tree.md)|1点変更・区間最小値・成立する演算|各 O(log N)|
|[Union-Find](algorithms/union-find.md)|根同士の結合・標準DSU・成分数・逆順処理・Rollbackの概要|各償却 O(α(N))|
|[グラフの典型](algorithms/graph-patterns.md)|トポロジカルソート・Warshall–Floyd・Kruskalの考え方|依存 O(V+E)・全点対 O(V³)|
|[木とダブリング](algorithms/tree-and-doubling.md)|K回移動・最小共通祖先LCA・木の距離|距離は各 O(log N)|
|[文字列処理](algorithms/string-patterns.md)|標準機能・ランレングス圧縮・Z-algorithm|圧縮 O(N)・一致 O(N+M)|

詳細解説は既存の[ソート](learning-notes/01_sorting.md)・[DP](learning-notes/03_dp.md)・[計算量](learning-notes/09_complexity.md)を参照します。ほかに[二分探索](learning-notes/02_binary_search.md)・[貪欲法](learning-notes/04_greedy.md)・[グラフ](learning-notes/05_graph.md)・[データ構造](learning-notes/06_data_structures.md)・[数学](learning-notes/07_math.md)・[bit演算](learning-notes/08_bit.md)があります。

## テクニック一覧

|資料|主な内容|時間の目安|
|---|---|---|
|[最大値と2番目の最大値](techniques/top-two-values.md)|同率を含む上位2要素・1要素の除外|O(N)|
|[差分更新](techniques/partial-updates.md)|変更先だけの比較・復元・成立条件|O(N+M)|
|[同点処理](techniques/tie-breaking.md)|タプル比較・min/max/sorted・境界テスト|比較 O(1)|
|[累積和・いもす法](techniques/prefix-sums-and-imos.md)|2次元累積和・区間加算の一括処理|O(N+Q)|
|[しゃくとり・区間集計](techniques/sliding-window-and-counting.md)|重複禁止の窓・累積和と頻度辞書|平均 O(N)|
|[連想配列・集合](techniques/hash-maps-and-sets.md)|dict・Counter・defaultdict・set、出現位置と二分探索|参照 平均 O(1)|
|[数列の並べ替え・最小交換回数](techniques/swap-sorting.md)|交換操作を出力する4本のテンプレート|順列 O(N)・ソート込み 平均 O(N log N)|
|[値から添字を逆引き](techniques/inverse-positions.md)|辞書・リストで現在位置を持ち、交換時に更新|参照 平均 O(1)|
|[座標圧縮](techniques/coordinate-compression.md)|順位への変換・元の値への復元・使い分け|O(N log N)|
|[区間マージ](techniques/interval-merging.md)|和集合・被覆長・いもすや貪欲との違い|O(N log N)|
|[1要素を左へ移動した結果の種類数](techniques/count-distinct-left-moves.md)|数え上げ・頻度管理・連続同値の代表化・正規化による重複除去|O(N)|
|[任意の目標文字列の部分列カウント](techniques/subsequence-counting.md)|dp[0]=1・接頭辞の方法数・逆順更新で同じ文字の二重使用を防ぐ|O(N・長さP)|

## コンテスト用の解答ファイルを作る

リポジトリ直下で実行します。初回は、サンプルの取得とテストに使う `oj` をインストールします。

```powershell
python -m pip install online-judge-tools
oj --version
```

AtCoderの問題ページを開き、そのURLを `setup_atcoder.py` に渡します。たとえば ABC213 C の場合は次の通りです。

```powershell
python setup_atcoder.py https://atcoder.jp/contests/abc213/tasks/abc213_c --template basic
```

`solutions/abc213/c/main.py` に入力処理のひな形が作られ、サンプル入出力は同じフォルダ内の `test/` に保存されます。問題文・制約・入出力形式・サンプルを抽出した `problem.md` も作成されます。問題文は閲覧用としてローカルに保存し、Gitの管理対象から除外しています。`--template basic` を省略すると、テンプレートを選ぶメニューが表示されます。Enterで `basic` を選べます。

VS Codeからは `Ctrl+Shift+P` → `Tasks: Run Task` → `AtCoder: Prepare problem` で、問題URLを入力するだけで準備できます。取得した `problem.md` は Markdown プレビュー（`Ctrl+Shift+V`）で読めます。

### コンテストの全問をまとめて準備する

ブラウザーで問題ページが開けるようになったら、リポジトリ直下の PowerShell で実行します。`$contest` と `$problems` を対象のABCに合わせて変更してください。

```powershell
$contest = 'abc488'
$problems = 'a', 'b', 'c', 'd', 'e', 'f', 'g'
foreach ($problem in $problems) {
    $url = "https://atcoder.jp/contests/$contest/tasks/${contest}_$problem"
    python setup_atcoder.py $url --template basic
    if ($LASTEXITCODE -ne 0) { Write-Warning "$problem の準備に失敗しました" }
}
```

各問題の `solutions/<コンテストID>/<問題記号>/` に `main.py` と公式サンプル用の `test/` が作られます。途中で取得に失敗した場合も次の問題へ進みます。ブラウザーで失敗した問題を開けるか確認し、問題URLがひな形と異なる場合は実際のURLで1問ずつ準備してください。

### 解答を書いている途中で再実行した場合

すでにある `main.py` はそのまま使われ、`--template basic` を指定していても保存済みの解答は上書きされません。既存の `test/` と `problem.md` もそのまま使われます。未取得のサンプル・問題文は再実行時に取得できます。

<a id="sample-test"></a>

### サンプルでテストする

VS Codeで解答ファイルを開き、`Ctrl+Shift+B` を押すと、その問題フォルダのサンプルを照合できます。各ケースの判定と実際の出力（Actual output）、期待する出力（Expected output）が左右に並び、見出しと区切り線はサンプルごとに色が変わります。長い行はターミナル幅に合わせて折り返します。幅が極端に狭い場合は上下に表示します。

`$contest` と `$problem` を実行したい問題に合わせ、リポジトリ直下から実行します。

```powershell
$contest = 'abc488'
$problem = 'c'
python -X utf8 scripts/test_solution.py "solutions/$contest/$problem/main.py"
```

`AC` なら実行したサンプルに一致しています。WindowsとLinuxの改行コードの違いを吸収して照合します。`No cases found` が出たら、その問題の `test/` に `.in` と `.out` のペアがあるか確認してください。

通常の `Ctrl+Shift+B` は自動モードです。厳密な照合に失敗した場合は、行順・要素順・1語の文字順を無視した照合も順に試します。`ORDER MATCH (lines)`、`ORDER MATCH (tokens)`、`ORDER MATCH (characters)` が表示されたら、順番や空白の違いを許すとサンプルに一致します。問題文でその並べ替えが許されるか確認してください。

自動モードでは、取得した `problem.md` から出力順の自由が明示された文や、文字の出現回数だけで答えが決まる条件を検出します。検出時は `Comparison rule detected from problem.md` と表示し、対応する照合方法を選びます。曖昧な表現や未対応の書き方では通常の厳密照合と `ORDER MATCH` の通知を使います。

順不同が許されることを確認済みの問題では、`test/comparison-mode.txt` に `unordered-lines`、`unordered-tokens`、`unordered-characters` のいずれかを1行で記録すると、問題文からの自動検出より優先されます。明示的に `--mode exact` を指定すると厳密照合できます。

出力順が自由と確認できた問題では、`Ctrl+Shift+P` → `Tasks: Run Task`（タスクの実行）から次のモードも選べます。

- `AtCoder: Test (unordered lines)` — 各行の要素の並びを保ち、行の順番を入れ替えても一致とする。
- `AtCoder: Test (unordered tokens)` — 空白区切りのすべての要素について、順番を入れ替えても一致とする。

どちらも同じ出力の出現回数まで比較します。問題文で許される並べ替えに合わせて選択してください。異なる内容にも複数の正解が存在する問題では、問題固有の条件を確認する必要があります。

### AtCoderに提出する

テストした問題フォルダで実行します。`oj login --check` でログイン状態を確認し、提出先とファイルを確かめてから確認プロンプトに `y` を入力します。

```powershell
oj login --check https://atcoder.jp/
$url = "https://atcoder.jp/contests/$contest/tasks/${contest}_$problem"
oj submit $url main.py
```

CLIから提出できない場合は、ブラウザーで対象問題の提出欄を開き、言語を選んで `main.py` の内容を貼り付けて提出できます。

## 自作・非公式のAtCoder予想問題

2026年12月20日のABCに向けたクリスマスの練習問題です。問題ページを開いて、まずはヒントを閉じたまま挑戦できます。配点と難易度は独自の想定です。

|自作予想問題|想定配点|独自の難易度目安|時間の目安|
|---|---|---|---|
|[C相当 — Christmas Illumination](contests/predictions/2026-christmas/C.md)|300点|650（茶）・反転後の最長点灯|O(N+Q)|
|[D相当 — Santa Claus and Snow](contests/predictions/2026-christmas/D.md)|400点|1050（緑）・移動と配達人数|O(N log N)|

## コンテスト振り返り一覧

[大会別に全件を見る](catalog/reviews.md)と、以前の問題別の振り返りもまとめて開けます。新しい記録は[記入欄](learning-notes/retry.md#template)を使えます。

<!-- reviews:start -->

|問題|時間|主な内容|振り返り|
|---|---|---|---|
|[ABC489 C　Meeting Room Reservation](contests/ABC489-C.md)|全室走査 O(NQ) → 半開区間・二分探索 O(N log N + Q log N)|会議中ずっと空いている部屋の数|[ABC489　振り返り](contests/ABC489.md)|
|[ABC489 D　Christmas Wish Exchange](contests/ABC489-D.md)|全配布 平均 O(N·2^N) → 再集計 O(N²) → 関数グラフ・入次数 O(N)|希望どおり交換できる最大人数|[ABC489　振り返り](contests/ABC489.md)|
|[ABC487 B　D/vided by 2](contests/ABC487-B.md)|逐次加算 O(1)（最大8枚） → 等比数列 O(1)（最大8枚）|満足度が目標以上になる最初の枚数|[ABC487　振り返り](catalog/reviews.md#abc487-review)|
|[ABC487 C　Melonpan](contests/ABC487-C.md)|O(N²)|端から端まで食べる最小マス数|[ABC487　振り返り](catalog/reviews.md#abc487-review)|
|[ABC487 E　D//v//sible](contests/ABC487-E.md)|O(A+B+log(pK))|A の倍数で B の倍数でない K 番目の桁数|[ABC487　振り返り](catalog/reviews.md#abc487-review)|
|[ABC484 C　Move One Card](contests/C-Move-One-Card.md)|O(N)|AをBにできるか|[ABC484　振り返り](catalog/reviews.md#abc484-review)|
|[ABC483 C　Second Choice Election](contests/ABC483-C.md)|O(N+M)|候補ごとの当選者|[ABC483　振り返り](catalog/reviews.md#abc483-review)|
|[ABC350 C　Sort](contests/ABC350-C.md)|逆引き辞書＋ソート 平均 O(N log N) → 逆引きリスト O(N) → 巡回置換 O(N)|昇順にする交換操作を出力|[ABC350　振り返り](catalog/reviews.md#abc350-review)|
|[ABC304 C　Virus](contests/ABC304-C.md)|O(N²)|最後に感染した人の判定|[ABC304　振り返り](catalog/reviews.md#abc304-review)|
|[ABC284 C　Count Connected Components](contests/ABC284-C.md)|DFS/BFS O(N+M) → Union-Find O(N+M α(N))|連結成分の数|[ABC284　振り返り](catalog/reviews.md#abc284-review)|
|[ABC240 C　Jumping Takahashi](contests/ABC240-C.md)|二択の列挙 O(2^N) → 集合で到達位置だけ保持 平均 O(Σ 到達数) → 到達可能性DP O(NX)|ちょうどXに着けるか|[ABC240　振り返り](catalog/reviews.md#abc240-review)|
|[ABC231 C　Counting 2](contests/ABC231-C.md)|毎回走査 O(NQ) → ソート・二分探索 O((N+Q) log N)|指定値以上の人数|[ABC231　振り返り](catalog/reviews.md#abc231-review)|
|[ABC213 C　Reorder Cards](contests/ABC213-C.md)|O(N log N)|残った座標を元の順で出す|[ABC213　振り返り](catalog/reviews.md#abc213-review)|
|[paiza B178　温度分布マップ](contests/paiza-B178.md)|同時更新 O(NM(N+M)) → 多始点BFS O(NM)|各マスの確定温度|[paiza　振り返り](catalog/reviews.md#paiza-review)|
|[paiza B185　L・O・V・E](contests/paiza-B185.md)|位置の全探索 O(N⁴) → 部分列DP O(N)|位置の選び方の総数|[paiza　振り返り](catalog/reviews.md#paiza-review)|
|[paiza S082　タイルの敷き詰め](contests/paiza-S082.md)|O(HW√(HW))|重ならない最大配置|[paiza　振り返り](catalog/reviews.md#paiza-review)|

<!-- reviews:end -->

## 今後の追加方法

1. [既存の目録](catalog/problems.md)を検索。`contests/ABCxxx-X.md` に要約・制約・最初の試行・反例・改善・正しさ・計算量・独立して動く解答例を書く。参照元と確認範囲を明記し、提出や本番の感想は記録がある場合に限る。
2. [困りごと索引](problem-solving-index.md)の対応する行に具体的な一手と相対リンクを追加。教材から索引へ戻れるようにして、既存の解説も活用する。新規ページは `mkdocs.yml` の nav に加える。
3. `scripts/library/` の目録に1回登録する。例えば ABC489 C の実際のレコードは `problems.py` の `problem("abc489-c", ...)`。状況、目的、手法、時間、空間、最初の一手、注意点の順に指定する。比較用の遅い解は `alternatives`、最後に主要解が並ぶ。`aliases="会議 空室"` のように編集用の別名を空白で区切り、`related` は既存IDで結ぶ。大会の振り返りは `reviews.py` に見出しを作り、問題側の `review` にそのIDを入れる。
4. Python操作は `operations.py` の該当する group に一つ登録。`op("extend", ...)` が入出力付きの実例。次は新規追加時の書式例（例のIDは未登録）。引数・戻り値・変更・時間・空間・失敗例・関連IDまで書く。

```python
op("reverse", "list.reverse()", "元の列を反転",
   "a = [1, 2]\na.reverse()\nprint(a)", "[2, 1]", "引数なし", "None",
   "元のリストを変更", "O(N)", "O(1)", "戻り値を代入しない", "abc484-c", "逆順")
```

例えば過去問を1件加える書式は次の通り。`practice.py` の既存レコードを書き換える場合も、IDは1か所に保つ。

```python
problem("abc088-b", "Card Game for Two", "交互にカードを取る", "最適な得点差",
        "降順ソート", "O(N log N)", "O(N)／O(N)", "交互に足し引き", "最後の1枚に注意",
        related="sort", aliases="カード 交互")
```

`catalog/` と `python/`、このページの catalog・reviews マーカー内は自動生成。本文はマーカーの外を編集する。生成した Markdown は Git 管理に含める。検索データと公開用コピーは `build/` にだけ出力する。公開用コピーにはローカルの `problem.md` や追加の解答フォルダを含めない。

## サイトで読む

VS Code では `Ctrl+Shift+P` → `Tasks: Run Task` → `教材: サイトをプレビュー`。起動後に [トップ](http://127.0.0.1:8000/atcoder-lib/) を開き、たとえば「会議」で検索する。環境に MkDocs がないときは下のインストール行を実行する。プロジェクト内だけに入れる場合は `python -m pip install --target build/deps -r requirements-docs.txt` でこのタスクから使える。

リポジトリ直下で実行。Python 3.11 以降を想定。生成・検査・単体テストは標準ライブラリのみ。Windows では VS Code のタスク実行から `教材: 一覧を生成` と `教材: 検査とテスト` も使える。`Ctrl+Shift+B` は引き続き解答のサンプルテスト。

```powershell
python -X utf8 scripts/catalog.py
python -X utf8 scripts/catalog.py --check
python -X utf8 -m unittest discover -s tests
python -m pip install -r requirements-docs.txt
python -X utf8 scripts/build_site.py
python -X utf8 scripts/build_site.py serve
```

[ローカルのプレビュー](http://127.0.0.1:8000/atcoder-lib/)を開く。終了は Ctrl+C。教材の元ファイルを変更したら再生成し、プレビューを再起動する。Git Bash・CI は `bash scripts/build_site.sh`、プレビューは末尾に `serve`。`main` 反映時は既存の GitHub Actions が [GitHub Pages](https://tokimeki-marinosuke.github.io/atcoder-lib/) に公開する。

サイトのトップでは教材の検索と条件の絞り込みができる。全文を探すときはヘッダーの MkDocs 検索を使う。JS が使えないときも各一覧のリンクから読める。コード例は独立して実行し、入力が必要なものは入力例を渡す。

ブラウザ検査は任意。Chrome と Python の Playwright を利用できる環境で、ビルド後に `python -X utf8 scripts/check_site.py` を実行する。テスト専用のローカルサーバーは検査終了時に停止する。コピーは選択されたコードを確認し、OS のクリップボードには書き込まない。
