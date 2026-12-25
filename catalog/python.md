# Pythonの書き方

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

Python 3.11。N は要素数、K はキー数、L は文字数。各行から動く例と実行結果へ。

## 入力・出力とループ

|操作|時間|主な内容|検索語|
|---|---|---|---|
|[`input()`](../python/input.md#py-input)|O(L)|1行を文字列として読む|標準入力・改行|
|[`sys.stdin.readline()`](../python/input.md#py-readline)|1行 O(L)|複数行の数値を読む|複数行・readline・改行|
|[`int(s)`](../python/input.md#py-int)|通常の整数 O(1)|整数1個を受け取る|数字・整数1個・変換|
|[`map(int, ...)`](../python/input.md#py-map)|生成 O(1)・全消費 O(N)|N Q を空白で区切って読む|N・Q・入力・一度きり|
|[`print(*a)`](../python/input.md#py-print)|O(出力長+N)|リストを空白区切りで出力|出力・改行・展開|
|[`range(start, stop, step)`](../python/input.md#py-range)|生成 O(1)・走査 O(N)|終端を除いて逆順に回す|逆順・終端|
|[`enumerate(a, start=0)`](../python/input.md#py-enumerate)|全体 O(N)|添字と値を同時に取る|添字・値・1始まり|
|[`zip(a, b)`](../python/input.md#py-zip)|2本の走査 O(min(N,M))|対応する値を組にする||
|[`a[i] と a[-1]`](../python/input.md#py-indexing)|O(1)|人番号を0始まりに変える|負の添字・1始まり・0始まり|
|[`break / continue`](../python/input.md#py-break)|制御1回 O(1)|飛ばすかループを抜けるか|continue・終了条件|

## リストと文字列

|操作|時間|主な内容|検索語|
|---|---|---|---|
|[`a[i], a[j] = a[j], a[i]`](../python/lists.md#py-swap)|O(1)|リストの2要素を交換する|交換・入れ替え・swap・添字|
|[`list(a) と内包表記`](../python/lists.md#py-list)|O(N)|初期化して条件に合う値を集める|初期化・配列・リスト・内包表記|
|[`二次元リスト`](../python/lists.md#py-matrix)|O(HW)|行ごとに別の配列を作る|二次元・参照共有・初期化|
|[`list.copy()`](../python/lists.md#py-copy)|浅い O(N)・行ごと O(HW)|浅いコピーと行のコピーを分ける|浅いコピー|
|[`list.append(x)`](../python/lists.md#py-append)|償却 O(1)|末尾に1個追加する|append・リスト・追加|
|[`list.extend(values)`](../python/lists.md#py-extend)|償却 O(M)|配列をまとめる。末尾に中身を順に足す|extend・配列をまとめる・一斉移動|
|[`list.pop(i=-1)`](../python/lists.md#py-pop)|末尾 償却 O(1)・先頭 O(N)|末尾と先頭から取り出す|pop(0)・取り出す|
|[`list.insert(i, x)`](../python/lists.md#py-insert)|最悪 O(N)|指定位置の前に挿入する||
|[`list.remove(x)`](../python/lists.md#py-remove)|O(N)|最初に一致した値を消す||
|[`list.index(x)`](../python/lists.md#py-index)|O(N)|最初の一致位置を知る||
|[`list.count(x)`](../python/lists.md#py-count)|O(N)|指定値の出現回数|何回|
|[`a[start:stop:step]`](../python/lists.md#py-slice)|取得 M 個で O(M)|部分列をコピーする|スライス|
|[`str.split(sep=None)`](../python/lists.md#py-split)|空白分割 O(L)|入力を空白で分ける||
|[`str.strip() / str.rstrip()`](../python/lists.md#py-strip)|O(L)|末尾の改行だけ除く|rstrip・改行|
|[`str.join(values)`](../python/lists.md#py-join)|O(合計長+N)|数列を1行の文字列に結合|join・連結|
|[`str.replace(old, new)`](../python/lists.md#py-replace)|1文字置換 O(L)|文字を置き換える|変更不可|
|[`str.find(sub) / str.index(sub)`](../python/lists.md#py-find)|1文字なら O(L)|部分文字列の始まりを探す|find・index|
|[`str(x)`](../python/lists.md#py-str)|通常の整数なら O(桁数)|数字を文字に変換||

## 辞書と集合

|操作|時間|主な内容|検索語|
|---|---|---|---|
|[`d[key] = value`](../python/dict.md#py-dict)|1件 平均 O(1)・全走査 O(K)|辞書に追加・更新する|辞書・追加・登録・更新・dict・キーがない|
|[`dict.get(key, default)`](../python/dict.md#py-get)|平均 O(1)|キーがないときだけ既定値を返す|dict.get・dict・get・キーがない・未登録・辞書・追加|
|[`dict.setdefault(key, default)`](../python/dict.md#py-setdefault)|1回 平均 O(1)|辞書に未登録なら追加しリストに集める|setdefault・辞書・追加・未登録|
|[`key in d`](../python/dict.md#py-in)|キー 平均 O(1)・値 O(K)|キーが存在するか確認|存在確認・辞書|
|[`dict.items()`](../python/dict.md#py-items)|生成 O(1)・走査 O(K)|辞書のキーと値を一緒に回す|items・keys・values|
|[`dict.pop(key) / del`](../python/dict.md#py-dict-pop)|平均 O(1)|キーを削除する|del・辞書・削除|
|[`set(a) / set.add(x)`](../python/dict.md#py-set)|生成 平均 O(N)・追加 平均 O(1)|重複を消して登録・存在確認|集合・重複・set.add|
|[`set.discard(x)`](../python/dict.md#py-discard)|平均 O(1)|なくても安全に消す||
|[`集合の和・積・差`](../python/dict.md#py-union)|平均 和 O(N+M)・積 O(min(N,M))・差 O(N)|共通・片方だけの要素を得る|集合演算|

## 二分探索と並べ替え

|操作|時間|主な内容|検索語|
|---|---|---|---|
|[`bisect_right(a, x)`](../python/bisect.md#py-bisect-right)|O(log N)|同じ値を通過して x 以下の個数を得る|bisect_right・bisect_right()・biseact_right・以下の個数・以下・最後の添字・&lt;=|
|[`bisect_left(a, x)`](../python/bisect.md#py-bisect-left)|O(log N)|x 未満を数え、全体から引いて x 以上の個数を得る|bisect_left・未満・以上・未満の個数・以上の個数・&lt;|
|[`insort(a, x)`](../python/bisect.md#py-insort)|最悪 O(N)|昇順を保って挿入||
|[`list.sort()`](../python/bisect.md#py-sort)|最悪 O(N log N)|元のリストを降順にする|sort・降順|
|[`sorted(a, key=...)`](../python/bisect.md#py-sorted)|最悪 O(N log N)|元の番号を残し複数条件で安定ソート|sorted・key・安定性・複数条件・タプル・元の番号|

## キュー・ヒープ・組合せ

|操作|時間|主な内容|検索語|
|---|---|---|---|
|[`collections.deque`](../python/tools.md#py-deque)|生成 O(N)・両端 各 O(1)|両端から入れて両端から取り出す|deque・popleft・appendleft・キュー|
|[`Counter(a)`](../python/tools.md#py-counter)|構築 平均 O(N)・参照 平均 O(1)|値の頻度を一度に数える|Counter・頻度|
|[`defaultdict(list)`](../python/tools.md#py-defaultdict)|1件 平均償却 O(1)・全体 平均 O(N)|値ごとに出現位置をまとめる|defaultdict・グループ|
|[`heapq.heappush / heappop`](../python/tools.md#py-heap)|構築 O(N)・追加と削除 O(log N)・先頭 O(1)|最小値を繰り返し取り出す|heapq・heappush・heappop・heapify・ヒープ|
|[`itertools.product`](../python/tools.md#py-product)|N択をr回、全要素を読むと O(r·N^r)|各回の選択を直積で列挙|直積・product|
|[`itertools.combinations`](../python/tools.md#py-combinations)|全要素を読むと O(r·C(N,r))|異なる位置から順序を無視して選ぶ|組合せ・組み合わせ・combinations|
|[`itertools.permutations`](../python/tools.md#py-permutations)|全要素を読むと O(r·P(N,r))|選ぶ順番も列挙する|順列・permutations|
|[`itertools.accumulate`](../python/tools.md#py-accumulate)|全体 O(N)|先頭に0を付けて累積和を作る|accumulate・累積和|

## 数と集計

|操作|時間|主な内容|検索語|
|---|---|---|---|
|[`// と %`](../python/numbers.md#py-floor)|O(1)|負数を含む商・余り・切り上げ|切り上げ・負数・商・余り・//・%|
|[`abs(x)`](../python/numbers.md#py-abs)|O(1)|原点からの距離を出す|絶対値|
|[`min(a)`](../python/numbers.md#py-min)|O(N)|一番小さい値を探す|一番小さい・空列|
|[`max(a)`](../python/numbers.md#py-max)|O(N)|一番大きい値を探す|一番大きい・空列|
|[`sum(a, start=0)`](../python/numbers.md#py-sum)|O(N)|合計や真の個数を得る|合計・何個・sum|
|[`any(a) / all(a)`](../python/numbers.md#py-any)|最悪 O(N)|一つでも真か、全部真か|any・all・空列|
|[`math.gcd(a, b)`](../python/numbers.md#py-gcd)|2整数で O(log(min(&#124;a&#124;,&#124;b&#124;)+2)) 回の剰余が目安|最大公約数を求める|gcd・最大公約数|
|[`math.isqrt(n)`](../python/numbers.md#py-isqrt)|固定幅 O(1)・多倍長は桁数依存|平方根の床を整数で得る|isqrt・平方根|
|[`float('inf')`](../python/numbers.md#py-inf)|O(1)|未到達を無限大にする|INF・無限大|
|[`n*(n-1)//2`](../python/numbers.md#py-pairs)|O(1)|同じ部屋の2人の組数を数える|組数・ペア|
