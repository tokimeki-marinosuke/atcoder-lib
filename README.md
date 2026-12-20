# atcoder-lib
自分用atcoderで問題を解くときに役立つ知識詰め合わせセット

## 技術名が分からないとき：困りごとから探す

[困りごと索引](problem-solving-index.md)で、**問題の言葉 → 最初に試すこと → 具体的な教材**をたどれます。

|今、何に困っている？|索引の入口|
|---|---|
|1個動かすとどこが変わる？ AをBにできる？|[操作・不一致区間・中央の確認](problem-solving-index.md#operation-and-comparison)|
|同じ結果を何度も数えてしまう|[重複除去・代表・正規化](problem-solving-index.md#counting-and-duplicates)|
|区間を何度も調べる・まとめて更新したい|[区間・範囲・更新](problem-solving-index.md#ranges-and-updates)|
|候補をどう絞る？ 正しいか、間に合うか不安|[候補の選択](problem-solving-index.md#search-and-choice)・[検証と計算量](problem-solving-index.md#complexity-and-correctness)|

## 問題を解くときの入口

[AtCoder・競技プログラミングの頻出技術 早見表](algorithms/common-techniques.md)に、問題の特徴から使う技術を選ぶ表と学習順序をまとめています。まず制約・更新の有無・単調性などを確認し、各解説へ進んでください。

**茶色から緑色を目指す方へ：** [基礎4項目と組み合わせの学習順](learning-notes/brown-to-green.md)を用意しています。[連想配列](techniques/hash-maps-and-sets.md) → [座標圧縮](techniques/coordinate-compression.md) → [累積和](techniques/prefix-sums-and-imos.md) → [二分探索](learning-notes/02_binary_search.md)の順に、使い分けと境界条件を確認できます。

## DFS・BFSを実践で使う

[DFS・BFS実践コースの学習順](learning-notes/graph-search-roadmap.md)から、「何を頂点・辺・状態にするか」を考え、基本コードを問題に合わせて変形する練習ができます。

|段階|資料|
|---|---|
|仕組みとモデル化|[基礎](learning-notes/05_graph.md) → [問題文からグラフへ](algorithms/dfs-bfs-modeling.md)|
|目的に合わせて変更|[到達・成分・グリッド・経路・複数始点](algorithms/dfs-bfs-patterns.md)・[変更行の比較](algorithms/dfs-bfs-transformations.md)|
|状態と探索の発展|[鍵・向き・0-1 BFS](algorithms/dfs-bfs-states.md)・[木・閉路・全探索・二部判定](algorithms/dfs-bfs-advanced.md)|
|探索を割当に使う|[二部マッチング](algorithms/bipartite-matching.md) → [paiza S082のタイル敷き詰め](contests/paiza-S082.md)|

## 図から読む

各解説の冒頭の「図でつかむ」で、**何をしたいか → 何を変えるか → 何が得られるか**を確認できます。図の具体例を見てから、本文の成立条件・計算量・実装へ進んでください。図はGitHub標準のMermaid表示に対応し、値や操作も文字で併記しています。

|つかみたいイメージ|図のある資料|
|---|---|
|問題の特徴から手法を選ぶ|[技術の入口マップ](algorithms/common-techniques.md)|
|区間の両端だけを変える|[いもす法](techniques/prefix-sums-and-imos.md)|
|窓を伸ばして、条件違反を取り除く|[しゃくとり](techniques/sliding-window-and-counting.md)|
|更新した葉から根まで値を直す|[セグメント木](algorithms/segment-tree.md)|
|小さい問題の答えを足して次へ進む|[階段DP](learning-notes/03_dp.md)|
|辞退者の票だけ動かして戻す|[ABC483 C](contests/ABC483-C.md)|

## 目的と資料の使い方

AtCoderで学んだアルゴリズムや、解けなかった問題から得た考え方を蓄積する、自分用のPython 3参考書です。問題固有の記録と再利用できる知識を分け、相互リンクで復習できるようにします。既存の[学習ノート総目次](learning-notes/README.md)も利用できます。

## アルゴリズム一覧

|資料|主な内容|
|---|---|
|[ソート](algorithms/sorting.md)|sort・sorted・key・複数条件の順位|
|[動的計画法](algorithms/dynamic-programming.md)|状態・初期条件・遷移・フィボナッチ・ナップサック|
|[計算量](algorithms/complexity.md)|NとMの違い・二重ループの総処理回数|
|[セグメント木](algorithms/segment-tree.md)|1点変更・区間最小値・成立する演算|
|[Union-Find](algorithms/union-find.md)|根同士の結合・標準DSU・成分数・逆順処理・Rollbackの概要|
|[グラフの典型](algorithms/graph-patterns.md)|トポロジカルソート・Warshall–Floyd・Kruskalの考え方|
|[木とダブリング](algorithms/tree-and-doubling.md)|K回移動・最小共通祖先LCA・木の距離|
|[文字列処理](algorithms/string-patterns.md)|標準機能・ランレングス圧縮・Z-algorithm|

詳細解説は既存の[ソート](learning-notes/01_sorting.md)・[DP](learning-notes/03_dp.md)・[計算量](learning-notes/09_complexity.md)を参照します。ほかに[二分探索](learning-notes/02_binary_search.md)・[貪欲法](learning-notes/04_greedy.md)・[グラフ](learning-notes/05_graph.md)・[データ構造](learning-notes/06_data_structures.md)・[数学](learning-notes/07_math.md)・[bit演算](learning-notes/08_bit.md)があります。

## テクニック一覧

|資料|主な内容|
|---|---|
|[最大値と2番目の最大値](techniques/top-two-values.md)|同率を含む上位2要素・1要素の除外|
|[差分更新](techniques/partial-updates.md)|変更先だけの比較・復元・成立条件|
|[同点処理](techniques/tie-breaking.md)|タプル比較・min/max/sorted・境界テスト|
|[累積和・いもす法](techniques/prefix-sums-and-imos.md)|2次元累積和・区間加算の一括処理|
|[しゃくとり・区間集計](techniques/sliding-window-and-counting.md)|重複禁止の窓・累積和と頻度辞書|
|[連想配列・集合](techniques/hash-maps-and-sets.md)|dict・Counter・defaultdict・set、出現位置と二分探索|
|[座標圧縮](techniques/coordinate-compression.md)|順位への変換・元の値への復元・使い分け|
|[区間マージ](techniques/interval-merging.md)|和集合・被覆長・いもすや貪欲との違い|
|[1要素を左へ移動した結果の種類数](techniques/count-distinct-left-moves.md)|数え上げ・頻度管理・連続同値の代表化・正規化による重複除去|
|[任意の目標文字列の部分列カウント](techniques/subsequence-counting.md)|dp[0]=1・接頭辞の方法数・逆順更新で同じ文字の二重使用を防ぐ|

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

|自作予想問題|想定配点|独自の難易度目安|
|---|---|---|
|[C相当 — Christmas Illumination](contests/predictions/2026-christmas/C.md)|300点|650（茶）|
|[D相当 — Santa Claus and Snow](contests/predictions/2026-christmas/D.md)|400点|1050（緑）|

## コンテスト振り返り一覧

|資料|学んだこと|
|---|---|
|[ABC483 C — Second Choice Election](contests/ABC483-C.md)|上位2候補、票の差分更新、全体でO(N+M)となる根拠|
|[ABC487 B — D/vided by 2](contests/ABC487-B.md)|等比数列、終了判定と更新順、愚直解との比較|
|[ABC487 C — Melonpan](contests/ABC487-C.md)|食べたマス数の偶奇、座標で訪問済みを管理できる条件|
|[ABC487 E — D//v//sible](contests/ABC487-E.md)|余りの周期、倍数の個数からK番目を求める二分探索|
|[C — Move One Card](contests/C-Move-One-Card.md)|最初・最後の不一致fir/finと、区間全体の左右1つずれの判定|
|[paiza S082 — タイルの敷き詰め](contests/paiza-S082.md)|市松模様の二部グラフ・増加道・反復Hopcroft–Karp|
|[paiza B178 — 温度分布マップ](contests/paiza-B178.md)|同時更新シミュレーションから多始点BFSへ・0℃と番兵の区別|
|[paiza B185 — L・O・V・E](contests/paiza-B185.md)|位置の全探索から部分列DPへ・途中の方法数を再利用|
|[ABC231 C — Counting 2](contests/ABC231-C.md)|ソートだけでなく境界取得を二分探索へ変え、条件を満たす個数を求める|
|[ABC213 C — Reorder Cards](contests/ABC213-C.md)|空行・空列の削除を、行と列の独立した座標圧縮へ置き換える|
|[ABC284 C — Count Connected Components](contests/ABC284-C.md)|根の種類と結合成功回数から連結成分数を管理する|
|[ABC304 C — Virus](contests/ABC304-C.md)|距離条件で辺をその場で作り、二次感染以降もBFSでたどる|
|[ABC240 C — Jumping Takahashi](contests/ABC240-C.md)|ジャンプ回数と位置を状態へ統合し、更新前後を分けるDP|

## 今後の追加方法

1. `contests/ABCxxx-X.md` に、問題概要・制約・当時の方針・不足していた考え方・正解法と計算量・解答例・正しさ・境界条件・学び・関連リンクを記録します。
2. 公式問題文を確認し、提出コードがなければ推測で再現しません。ユーザー共有の本文などを用いた場合は出典と確認範囲を明記します。
3. 再利用できる知識は既存の `algorithms/`・`techniques/`・`learning-notes/` を探して追記し、同じ解説の重複を避けます。
4. 問題記録と技術資料を相互リンクし、この目次にも追加します。コードを単独で実行し、同点・最小入力などを検証します。
5. [困りごと索引](problem-solving-index.md)の既存の行へ教材を対応付け、該当する困りごとがない場合は行を追加します。新規教材には索引への戻りリンクも付けます。
6. 新しいファイルを作った場合は、`mkdocs.yml` の `nav` にも追加します。載せ忘れやリンク切れはサイトのビルドで失敗として検出されます。

## サイトで読む

`main` に反映すると、GitHub Actions が教材を [GitHub Pages](https://tokimeki-marinosuke.github.io/atcoder-lib/) へ公開します。図・検索・左側の目次付きで読めます。

手元で確認するときは、`pip install -r requirements-docs.txt` の後、リポジトリ直下で `bash scripts/build_site.sh serve` を実行し、`http://127.0.0.1:8000` を開きます。

各Pythonコードブロックは独立したプログラムです。入力を読む例は `python3 main.py < input.txt` で実行できます。固定データを含む例は `python3 main.py` で実行してください。

計算量や式は、数式表示の機能がない画面でも読める通常の文字で記載しています。長い式はテキスト欄に分け、特殊な記号には本文で意味を補足します。

今回追加した頻出技術のコード例と参照解との比較は、リポジトリ直下で `python3 -m unittest discover -s tests -v` を実行すると再検証できます。外部パッケージは不要です。
