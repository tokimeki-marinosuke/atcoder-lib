# 旧教材と現在の入口

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

改修前の `b7de419` を基準にした対応表。元のパスはすべて維持。リンク数は Markdown のリンク記法、固定アンカー数は明示した id を計数。章見出しの自動生成IDと区別します。

旧54ページは問題15本（振り返り一覧13本と予想2本）、技術・学習ノート37本、入口2本。リンク559件（内部520件）、固定アンカー25件。番号が未記載だったカード移動は公式との照合で ABC484 C に対応。左移動の教材も同じ設定の ABC484 D から引けます。

旧ノート内の練習先・逆順処理の関連問題と、解答フォルダでのみ扱っていた練習先を含めて集約。設問が同じものは1件とし、別解はその中で比較します。新たに ABC489 C・D と paiza の仕事を収録。章中の短い例や確認問題は別枠です。

`sorting/sort.md` は本文がないため除外。個人の作業中の解答・取得した問題文・提出履歴は収集しません。末尾に引用符がある旧フォルダの C/D は自作予想に対応し、公式の ABC489 から分離。大会の記入用紙は振り返り一覧から開けます。

|旧パス＝現在のパス|旧リンク数|旧固定アンカー|目録IDと章|
|---|---|---|---|
|[README.md](../README.md)|72|—|入口を維持|
|[problem-solving-index.md](../problem-solving-index.md)|85|operation-and-comparison,counting-and-duplicates,ranges-and-updates,search-and-choice,graphs-and-states,complexity-and-correctness|入口を維持|
|[algorithms/bipartite-matching.md](../algorithms/bipartite-matching.md)|4|basic-matching,hopcroft-karp|[matching](../algorithms/bipartite-matching.md#basic-matching) / [hopcroft](../algorithms/bipartite-matching.md#hopcroft-karp)|
|[algorithms/common-techniques.md](../algorithms/common-techniques.md)|42|—|[common](../algorithms/common-techniques.md)|
|[algorithms/complexity.md](../algorithms/complexity.md)|6|—|[total](../algorithms/complexity.md)|
|[algorithms/dfs-bfs-advanced.md](../algorithms/dfs-bfs-advanced.md)|6|tree,cycle,backtracking,bipartite|[tree](../algorithms/dfs-bfs-advanced.md#tree) / [cycle](../algorithms/dfs-bfs-advanced.md#cycle) / [backtracking](../algorithms/dfs-bfs-advanced.md#backtracking) / [bipartite](../algorithms/dfs-bfs-advanced.md#bipartite)|
|[algorithms/dfs-bfs-modeling.md](../algorithms/dfs-bfs-modeling.md)|9|—|[model](../algorithms/dfs-bfs-modeling.md) / [virus](../algorithms/dfs-bfs-modeling.md#model-dfs-bfs-modeling-virus)|
|[algorithms/dfs-bfs-patterns.md](../algorithms/dfs-bfs-patterns.md)|5|reachability,components,grid,path,multi-source|[reachability](../algorithms/dfs-bfs-patterns.md#reachability) / [components](../algorithms/dfs-bfs-patterns.md#components) / [grid](../algorithms/dfs-bfs-patterns.md#grid) / [path](../algorithms/dfs-bfs-patterns.md#path) / [multi-source](../algorithms/dfs-bfs-patterns.md#multi-source)|
|[algorithms/dfs-bfs-states.md](../algorithms/dfs-bfs-states.md)|3|key-state,zero-one,direction-state|[key-state](../algorithms/dfs-bfs-states.md#key-state) / [zero-one](../algorithms/dfs-bfs-states.md#zero-one) / [direction](../algorithms/dfs-bfs-states.md#direction-state)|
|[algorithms/dfs-bfs-transformations.md](../algorithms/dfs-bfs-transformations.md)|15|—|[transform](../algorithms/dfs-bfs-transformations.md)|
|[algorithms/dynamic-programming.md](../algorithms/dynamic-programming.md)|8|—|[dp](../algorithms/dynamic-programming.md)|
|[algorithms/graph-patterns.md](../algorithms/graph-patterns.md)|7|—|[kahn](../algorithms/graph-patterns.md#kahn) / [floyd](../algorithms/graph-patterns.md#floyd) / [kruskal](../algorithms/graph-patterns.md#method-kruskal)|
|[algorithms/segment-tree.md](../algorithms/segment-tree.md)|4|—|[segment](../algorithms/segment-tree.md)|
|[algorithms/sorting.md](../algorithms/sorting.md)|6|—|[sort](../algorithms/sorting.md)|
|[algorithms/string-patterns.md](../algorithms/string-patterns.md)|3|—|[rle](../algorithms/string-patterns.md#rle) / [z](../algorithms/string-patterns.md#z)|
|[algorithms/tree-and-doubling.md](../algorithms/tree-and-doubling.md)|5|—|[doubling](../algorithms/tree-and-doubling.md#doubling) / [lca](../algorithms/tree-and-doubling.md#method-lca)|
|[algorithms/union-find.md](../algorithms/union-find.md)|7|—|[dsu](../algorithms/union-find.md) / [reverse-dsu](../algorithms/union-find.md#reverse-dsu) / [rollback](../algorithms/union-find.md#rollback)|
|[techniques/coordinate-compression.md](../techniques/coordinate-compression.md)|8|—|[compression](../techniques/coordinate-compression.md)|
|[techniques/count-distinct-left-moves.md](../techniques/count-distinct-left-moves.md)|6|—|[abc484-d](../techniques/count-distinct-left-moves.md)|
|[techniques/hash-maps-and-sets.md](../techniques/hash-maps-and-sets.md)|6|—|[hash](../techniques/hash-maps-and-sets.md) / [positions](../techniques/hash-maps-and-sets.md#positions)|
|[techniques/interval-merging.md](../techniques/interval-merging.md)|6|—|[merging](../techniques/interval-merging.md)|
|[techniques/partial-updates.md](../techniques/partial-updates.md)|5|—|[partial](../techniques/partial-updates.md)|
|[techniques/prefix-sums-and-imos.md](../techniques/prefix-sums-and-imos.md)|9|—|[prefix](../techniques/prefix-sums-and-imos.md#prefix) / [imos](../techniques/prefix-sums-and-imos.md#imos) / [rectangle](../techniques/prefix-sums-and-imos.md#rectangle)|
|[techniques/sliding-window-and-counting.md](../techniques/sliding-window-and-counting.md)|4|—|[sliding](../techniques/sliding-window-and-counting.md) / [sum-k](../techniques/sliding-window-and-counting.md#sum-k)|
|[techniques/subsequence-counting.md](../techniques/subsequence-counting.md)|5|—|[subsequence](../techniques/subsequence-counting.md)|
|[techniques/tie-breaking.md](../techniques/tie-breaking.md)|4|—|[tie](../techniques/tie-breaking.md)|
|[techniques/top-two-values.md](../techniques/top-two-values.md)|6|—|[top-two](../techniques/top-two-values.md)|
|[learning-notes/01_sorting.md](../learning-notes/01_sorting.md)|7|—|[merge-sort](../learning-notes/01_sorting.md#merge-sort)|
|[learning-notes/02_binary_search.md](../learning-notes/02_binary_search.md)|9|—|[binary](../learning-notes/02_binary_search.md) / [nearest](../learning-notes/02_binary_search.md#demo-02-binary-search-nearest) / [budget](../learning-notes/02_binary_search.md#demo-02-binary-search-budget)|
|[learning-notes/03_dp.md](../learning-notes/03_dp.md)|12|—|[stairs](../learning-notes/03_dp.md#stairs) / [dp-interval](../learning-notes/03_dp.md#interval-dp) / [lis](../learning-notes/03_dp.md#method-lis)|
|[learning-notes/04_greedy.md](../learning-notes/04_greedy.md)|6|—|[greedy](../learning-notes/04_greedy.md)|
|[learning-notes/05_graph.md](../learning-notes/05_graph.md)|9|—|[bfs](../learning-notes/05_graph.md) / [dijkstra](../learning-notes/05_graph.md#method-dijkstra) / [dfs](../learning-notes/05_graph.md#demo-05-graph-dfs) / [stack](../learning-notes/05_graph.md#demo-05-graph-stack)|
|[learning-notes/06_data_structures.md](../learning-notes/06_data_structures.md)|9|—|[structures](../learning-notes/06_data_structures.md) / [fenwick](../learning-notes/06_data_structures.md#method-fenwick)|
|[learning-notes/07_math.md](../learning-notes/07_math.md)|5|—|[math](../learning-notes/07_math.md) / [sieve](../learning-notes/07_math.md#demo-07-math-sieve)|
|[learning-notes/08_bit.md](../learning-notes/08_bit.md)|5|—|[bit](../learning-notes/08_bit.md) / [submask](../learning-notes/08_bit.md#demo-08-bit-submask)|
|[learning-notes/09_complexity.md](../learning-notes/09_complexity.md)|8|—|[estimates](../learning-notes/09_complexity.md)|
|[learning-notes/brown-to-green.md](../learning-notes/brown-to-green.md)|31|—|[course](../learning-notes/brown-to-green.md)|
|[learning-notes/graph-search-roadmap.md](../learning-notes/graph-search-roadmap.md)|12|—|[roadmap](../learning-notes/graph-search-roadmap.md)|
|[learning-notes/README.md](../learning-notes/README.md)|13|—|[order](../learning-notes/README.md)|
|[contests/ABC213-C.md](../contests/ABC213-C.md)|5|—|[abc213-c](../contests/ABC213-C.md)|
|[contests/ABC231-C.md](../contests/ABC231-C.md)|6|—|[abc231-c](../contests/ABC231-C.md)|
|[contests/ABC240-C.md](../contests/ABC240-C.md)|7|—|[abc240-c](../contests/ABC240-C.md)|
|[contests/ABC284-C.md](../contests/ABC284-C.md)|7|—|[abc284-c](../contests/ABC284-C.md)|
|[contests/ABC304-C.md](../contests/ABC304-C.md)|7|—|[abc304-c](../contests/ABC304-C.md)|
|[contests/ABC483-C.md](../contests/ABC483-C.md)|8|—|[abc483-c](../contests/ABC483-C.md)|
|[contests/ABC487-B.md](../contests/ABC487-B.md)|9|loop-invariant,stress-test|[abc487-b](../contests/ABC487-B.md)|
|[contests/ABC487-C.md](../contests/ABC487-C.md)|7|parity|[abc487-c](../contests/ABC487-C.md)|
|[contests/ABC487-E.md](../contests/ABC487-E.md)|8|remainder-period,kth-value|[abc487-e](../contests/ABC487-E.md)|
|[contests/C-Move-One-Card.md](../contests/C-Move-One-Card.md)|2|—|[abc484-c](../contests/C-Move-One-Card.md)|
|[contests/paiza-B178.md](../contests/paiza-B178.md)|4|—|[paiza-b178](../contests/paiza-B178.md)|
|[contests/paiza-B185.md](../contests/paiza-B185.md)|4|—|[paiza-b185](../contests/paiza-B185.md)|
|[contests/paiza-S082.md](../contests/paiza-S082.md)|6|—|[paiza-s082](../contests/paiza-S082.md)|
|[contests/predictions/2026-christmas/C.md](../contests/predictions/2026-christmas/C.md)|3|—|[prediction-c](../contests/predictions/2026-christmas/C.md)|
|[contests/predictions/2026-christmas/D.md](../contests/predictions/2026-christmas/D.md)|4|—|[prediction-d](../contests/predictions/2026-christmas/D.md)|
