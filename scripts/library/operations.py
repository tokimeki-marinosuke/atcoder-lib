"""辞典の本文。出力例と入力例も同じレコードに持ち、テストでコードを実行する。"""
from .records import Approach, Entry, Operation

GROUPS = {
    "input": "入力・出力とループ",
    "lists": "リストと文字列",
    "dict": "辞書と集合",
    "bisect": "二分探索と並べ替え",
    "tools": "キュー・ヒープ・組合せ",
    "numbers": "数と集計",
}
OPERATIONS = []


def op(key, title, goal, code, output, args, result, change, time, space, trap,
       related, aliases="", *, stdin="", extra=""):
    slug = "py-" + key
    item = Entry(slug, "Python", title, f"python/{group}.md#{slug}", goal,
                 [Approach(GROUPS[group], time)], "Python 3", aliases.split(),
                 related.split(), trap=trap, space=space)
    OPERATIONS.append(Operation(item, code, output, args, result, change, stdin, extra))


group = "input"
op("input", "input()", "1行を文字列として読む",
   "s = input()\nprint(repr(s))", "' ABC'", "引数なし。任意の prompt は出力される", "末尾の改行を除く str",
   "入力を1行消費", "O(L)", "O(L)", "空白は残る。EOF は EOFError。ジャッジで案内を出さない",
   "abc488-a", "標準入力 改行", stdin=" ABC\n")
op("readline", "sys.stdin.readline()", "複数行の数値を読む",
   "import sys\ninput = sys.stdin.readline\nn = int(input())\nrows = [list(map(int, input().split())) for _ in range(n)]\nprint(rows)",
   "[[1, 2], [3, 4]]", "引数なしで1行。任意の size は最大文字数", "改行があれば含む str。EOF は空文字列",
   "入力位置が進む", "1行 O(L)", "1行 O(L)、保存は全入力分", "文字列なら改行を除く。整数変換は前後の空白を許す",
   "abc489-c", "複数行 readline 改行", stdin="2\n1 2\n3 4\n")
op("int", "int(s)", "整数1個を受け取る", "n = int(input())\nprint(n + 1)", "43",
   "数または文字列。文字列の基数は既定10。引数なしなら0", "int", "変えない", "通常の整数 O(1)", "O(1)",
   "int('3.5') は ValueError。巨大な十進文字列は桁数に依存", "abc487-a", "数字 整数1個 変換", stdin="42\n")
op("map", "map(int, ...)", "N Q を空白で区切って読む",
   "it = map(int, input().split())\nN, Q = it\nprint(N, Q, list(it))", "3 4 []",
   "関数と1本以上の iterable。複数なら最短まで", "遅延イテレータ。展開時に各値を変換",
   "元のリストは不変。イテレータは消費", "生成 O(1)・全消費 O(N)", "変換器 O(1)、split は入力分",
   "再利用するなら最初に list 化。2変数に3要素は展開できない", "abc489-c", "N Q 入力 一度きり", stdin="3 4\n")
op("print", "print(*a)", "リストを空白区切りで出力", "a = [2, 3]\nprint(*a)\nprint(*a, sep=',', end='!')",
   "2 3\n2,3!", "任意個。sep は空白、end は改行、file は標準出力、flush は False が既定",
   "None", "出力のみ", "O(出力長+N)", "展開 O(N)", "print(a) は括弧も出す。巨大な展開に注意",
   "abc213-c", "出力 改行 展開")
op("range", "range(start, stop, step)", "終端を除いて逆順に回す",
   "print(list(range(3)))\nprint(list(range(2, -1, -1)))", "[0, 1, 2]\n[2, 1, 0]",
   "整数 stop 必須。start=0、step=1。step は0以外", "range。終端 stop は含まない", "不変",
   "生成 O(1)・走査 O(N)", "O(1)、list 化 O(N)", "逆順で0を含めるなら stop は -1", "paiza-b185", "逆順 終端")
op("enumerate", "enumerate(a, start=0)", "添字と値を同時に取る",
   "for i, v in enumerate([8, 5], 1):\n    print(i, v)", "1 8\n2 5",
   "iterable と任意の開始番号 int", "(番号, 値) を順に返す", "元のリストは変えない",
   "全体 O(N)", "O(1)", "開始番号を1にしても配列の先頭添字は0", "abc489-c", "添字 値 1始まり")
op("zip", "zip(a, b)", "対応する値を組にする",
   "print(list(zip([1, 2], [3])))", "[(1, 3)]", "任意個の iterable。strict=False が既定",
   "タプルのイテレータ。最短まで", "入力イテレータを消費", "2本の走査 O(min(N,M))", "2本なら O(1)、保存分は別",
   "長さ違いを検出するなら strict=True（3.10以降）。別々にソートした後の組は元に戻らない", "abc489-c")
op("indexing", "a[i] と a[-1]", "人番号を0始まりに変える", "a = [7, 8, 9]\np = 1\nprint(a[p-1], a[-1])", "7 9",
   "リストと整数添字。−N から N−1", "指定要素。−1 は末尾", "読むだけ", "O(1)", "O(1)",
   "p=0 を引くと想定外に末尾を読める。空なら IndexError", "abc489-d", "負の添字 1始まり 0始まり")
op("break", "break / continue", "飛ばすかループを抜けるか",
   "for v in [0, 1, 2, 3]:\n    if v == 0:\n        continue\n    if v == 2:\n        break\n    print(v)", "1",
   "引数なし。最も内側のループで使う", "continue は次の周、break はループ終了", "ループ制御のみ",
   "制御1回 O(1)", "O(1)", "while の更新を continue で飛ばすと無限ループ", "abc487-b", "continue 終了条件")

group = "lists"
op("swap", "a[i], a[j] = a[j], a[i]", "リストの2要素を交換する",
   "a = [30, 10, 20]\na[0], a[1] = a[1], a[0]\nprint(a)", "[10, 30, 20]",
   "リストと有効な2つの添字", "代入文なので戻り値なし", "元のリストの2位置が入れ替わる",
   "O(1)", "O(1)", "値から添字を引く辞書も使っている場合は、移動する2値の位置も更新する",
   "inverse-positions swap-sorting abc350-c", "交換 入れ替え swap 添字")
op("list", "list(a) と内包表記", "初期化して条件に合う値を集める",
   "a = [0] * 3\nprint(a, [i*i for i in range(5) if i % 2 == 0])", "[0, 0, 0] [0, 4, 16]",
   "list は任意の iterable。省略で空。繰り返し数は整数", "新しい list", "元の列は不変",
   "O(N)", "O(N)", "可変要素を掛け算で複製すると参照を共有する", "abc489-d", "初期化 配列 リスト 内包表記")
op("matrix", "二次元リスト", "行ごとに別の配列を作る",
   "a = [[0] * 2 for _ in range(2)]\na[0][1] = 5\nprint(a)", "[[0, 5], [0, 0]]",
   "高さ H、幅 W は非負整数", "a[行][列] の順", "代入した行だけ変更", "O(HW)", "O(HW)",
   "[[0]*W]*H は全行が同じ。1か所の更新が全行に出る", "abc487-c", "二次元 参照共有 初期化")
op("copy", "list.copy()", "浅いコピーと行のコピーを分ける",
   "a = [[1]]\nb = a.copy()\nc = [row[:] for row in a]\na[0][0] = 7\nprint(b, c)", "[[7]] [[1]]",
   "引数なし", "外側が別の list", "要素の参照は共有", "浅い O(N)・行ごと O(HW)", "O(N)・O(HW)",
   "b=a では外側も同じ。さらに深い入れ子は行のコピーでも共有", "paiza-b178", "浅いコピー")
op("append", "list.append(x)", "末尾に1個追加する", "a = [1]\nr = a.append([2, 3])\nprint(a, r)", "[1, [2, 3]] None",
   "任意の値1個", "None", "末尾にその値を追加", "償却 O(1)", "追加1枠、再確保時 O(N)",
   "a = a.append(x) で a が None になる", "abc488-d py-extend", "append リスト 追加")
op("extend", "list.extend(values)", "配列をまとめる。末尾に中身を順に足す",
   "a = [1]\na.extend([2, 3])\nprint(a)", "[1, 2, 3]", "必須の iterable 1本、長さ M", "None",
   "受け手を変更。渡したリストは不変", "償却 O(M)", "追加 M 枠。再確保時 O(N+M)",
   "append([2,3]) は入れ子。文字列を extend すると1文字ずつ入る", "abc488-d py-append", "extend 配列をまとめる 一斉移動")
op("pop", "list.pop(i=-1)", "末尾と先頭から取り出す", "a = [4, 5, 6]\nprint(a.pop(), a.pop(0), a)", "6 4 [5]",
   "整数添字を省略すると末尾", "削除した値", "1個短くなる", "末尾 償却 O(1)・先頭 O(N)", "通常 O(1)",
   "空なら IndexError。先頭を繰り返し取るなら deque", "abc489-d py-deque", "pop(0) 取り出す")
op("insert", "list.insert(i, x)", "指定位置の前に挿入する", "a = [1, 3]\na.insert(1, 2)\nprint(a)", "[1, 2, 3]",
   "整数添字と値", "None", "後ろをずらす", "最悪 O(N)", "追加1枠、再確保時 O(N)",
   "探索が速くても要素の移動が残る", "abc484-c py-insort")
op("remove", "list.remove(x)", "最初に一致した値を消す", "a = [2, 3, 2]\na.remove(2)\nprint(a)", "[3, 2]",
   "値1個", "None", "先頭の一致を削除", "O(N)", "通常 O(1)", "添字指定は pop。見つからないと ValueError", "abc484-c")
op("index", "list.index(x)", "最初の一致位置を知る", "print([4, 2, 4].index(4, 1))", "2",
   "値。任意の start=0, stop=長さで半開区間", "元の列の0始まりの添字", "不変", "O(N)", "O(1)",
   "存在しないと ValueError。毎回検索すると二重ループ", "abc231-c")
op("count", "list.count(x)", "指定値の出現回数", "print([1, 1, 3].count(1))", "2", "値1個",
   "int。不在は0", "不変", "O(N)", "O(1)", "種類ごとに繰り返すなら Counter", "abc488-c py-counter", "何回")
op("slice", "a[start:stop:step]", "部分列をコピーする", "a = [1, 2, 3, 4]\nprint(a[1:3], a[::-1])", "[2, 3] [4, 3, 2, 1]",
   "整数を省略可。既定で全体、刻み1。逆順時は右から左へ", "stop を除いた新しい list", "浅いコピー",
   "取得 M 個で O(M)", "O(M)", "ループ内で a[:i] を作り続けると合計 O(N²)", "abc489-c", "スライス")
op("split", "str.split(sep=None)", "入力を空白で分ける",
   "print(' a  b '.split(), 'a,,b'.split(','))", "['a', 'b'] ['a', '', 'b']",
   "区切り文字を省略すれば連続空白をまとめる。maxsplit=-1 は制限なし", "list[str]", "不変",
   "空白分割 O(L)", "O(L)", "split(' ') は連続スペースで空文字を作る", "abc489-c")
op("strip", "str.strip() / str.rstrip()", "末尾の改行だけ除く",
   "s = ' a \\n'\nprint(repr(s.strip()), repr(s.rstrip('\\n')))", "'a' ' a '",
   "除去する文字の集合を文字列で指定。省略で空白類", "strip は両端、rstrip は右端を削った str", "不変",
   "O(L)", "O(L)", "rstrip('ab') は接尾辞 ab の削除とは異なる", "abc488-a", "rstrip 改行")
op("join", "str.join(values)", "数列を1行の文字列に結合",
   "print(' '.join(map(str, [2, 3])))", "2 3", "区切り文字と文字列の iterable", "連結した str", "不変",
   "O(合計長+N)", "O(合計長+N)", "整数のまま渡すと TypeError", "abc488-b", "join 連結")
op("replace", "str.replace(old, new)", "文字を置き換える",
   "s = 'aaa'\nprint(s.replace('a', 'b', 2), s)", "bba aaa", "元と先の str。第3引数 count 省略で全部", "置換後の str",
   "元の文字列は不変", "1文字置換 O(L)", "O(出力長)", "s[0]='b' はできない。戻り値を使う", "abc488-c", "変更不可")
op("find", "str.find(sub) / str.index(sub)", "部分文字列の始まりを探す",
   "s = 'abca'\nprint(s.find('z'), s.index('a', 1))", "-1 3", "探す str と任意の start, end。省略で全体",
   "最初の添字。なければ find は −1、index は ValueError", "不変", "1文字なら O(L)", "O(1)（1文字）",
   "if s.find(x) では先頭の0が偽、不在の−1が真", "abc488-a", "find index")
op("str", "str(x)", "数字を文字に変換", "print(str(12) + '3', int('012') + 3)", "123 15",
   "対象1個。省略で空文字列", "str", "不変", "通常の整数なら O(桁数)", "O(桁数)", "文字列比較では '10' < '2'。巨大整数の変換費は別", "abc487-e")

group = "dict"
op("dict", "d[key] = value", "辞書に追加・更新する", """d = {}
d["赤"] = 2
d["赤"] += 1
print(d.get("青", 0))
print("青" in d)
d["青"] = d.get("青", 0) + 1
for key, value in d.items():
    print(key, value)""", "0\nFalse\n赤 3\n青 1", "キーはハッシュ可能な値。値は任意。{} または dict() で空",
   "代入文に返り値はない。d[key] は保存した値", "新規登録または上書き",
   "1件 平均 O(1)・全走査 O(K)", "追加1件、全体 O(K)",
   "未登録を直接読むと KeyError。list は変更可能でハッシュできない。要素もハッシュ可能なら tuple にする",
   "abc213-c frequency py-get", "辞書 追加 登録 更新 dict キーがない",
   extra="入力 N 個が全部同じなら異なるキー K は1。辞書が持つのは K 件。`d.update({'赤': 9})` なら既存値も上書きし、追加した項目数に比例する平均時間がかかる。")
op("get", "dict.get(key, default)", "キーがないときだけ既定値を返す",
   "d = {'赤': 0}\nprint(d.get('青', 5), d.get('赤', 5), d)", "5 0 {'赤': 0}",
   "必須はキー。default 省略で None", "登録値または既定値", "登録しない", "平均 O(1)", "O(1)",
   "値0も有効。if d.get(k) で存在を判定しない。集計なら d[k] = d.get(k, 0) + 1",
   "frequency abc488-f py-dict py-setdefault", "dict.get dict get キーがない 未登録 辞書 追加")
op("setdefault", "dict.setdefault(key, default)", "辞書に未登録なら追加しリストに集める",
   "d = {}\nfor v in [4, 6]:\n    d.setdefault('赤', []).append(v)\nprint(d)", "{'赤': [4, 6]}",
   "キー必須。default は省略で None", "既存値または新規登録した値", "既存キーを上書きしない", "1回 平均 O(1)", "新規1枠＋値",
   "既存値が数なら append できない。既定値の式は毎回評価される", "abc483-c py-defaultdict", "setdefault 辞書 追加 未登録")
op("in", "key in d", "キーが存在するか確認", "d = {'a': 0}\nprint('a' in d, 0 in d, 0 in d.values())",
   "True False True", "キーと辞書", "bool", "不変", "キー 平均 O(1)・値 O(K)", "O(1)",
   "辞書をそのまま調べるとキーが対象。list の in は O(N)", "abc488-b", "存在確認 辞書")
op("items", "dict.items()", "辞書のキーと値を一緒に回す",
   "d = {'a': 1, 'b': 2}\nfor k, v in d.items():\n    print(k, v)", "a 1\nb 2", "引数なし。keys() はキー、values() は値",
   "挿入順のビュー。要素は (キー, 値)", "走査だけなら不変", "生成 O(1)・走査 O(K)", "ビュー O(1)",
   "走査中の追加・削除は RuntimeError の元。消すなら list(d) のコピーを回す", "abc488-f", "items keys values")
op("dict-pop", "dict.pop(key) / del", "キーを削除する", "d = {'a': 1, 'b': 2}\nprint(d.pop('a'), d.pop('c', 0))\ndel d['b']\nprint(d)",
   "1 0\n{}", "キー。pop のみ任意の不在時の値", "pop は削除値、不在なら指定値。del は文", "該当キーを削除",
   "平均 O(1)", "O(1)", "既定値なしで不在なら両方 KeyError", "abc488-f", "del 辞書 削除")
op("set", "set(a) / set.add(x)", "重複を消して登録・存在確認",
   "s = set([1, 1, 3])\ns.add(2)\nprint(2 in s, len(s))", "True 3", "set は iterable を省略可。add はハッシュ可能な値1個",
   "集合、add は None", "add は同じ集合を更新", "生成 平均 O(N)・追加 平均 O(1)", "O(K)",
   "{} は辞書。個数や元の順番が必要なら集合だけでは足りない", "abc488-b", "集合 重複 set.add")
op("discard", "set.discard(x)", "なくても安全に消す", "s = {1}\ns.discard(2)\ns.remove(1)\nprint(s)", "set()",
   "値1個", "None", "存在すれば削除", "平均 O(1)", "O(1)", "set.remove は不在で KeyError", "abc487-d")
op("union", "集合の和・積・差", "共通・片方だけの要素を得る",
   "a, b = {1, 2}, {2, 3}\nprint(len(a | b), a & b, a - b)", "3 {2} {1}",
   "左右に集合。大きさ N, M", "新しい set。順に和・共通・左のみ", "元は不変",
   "平均 和 O(N+M)・積 O(min(N,M))・差 O(N)", "結果の件数分", "差は左右が逆なら結果も違う", "abc487-d", "集合演算")
group = "bisect"
BISECT = """from bisect import bisect_left, bisect_right

a = [1, 3, 5, 5, 5, 7, 9]
l = bisect_left(a, 5)   # 2
r = bisect_right(a, 5)  # 5
print(a[:l], a[l:r], a[r:])"""
BOUNDARIES = """
最後の5の添字は4。戻り値 r は5。`a[r]` を読めるのは `r < len(a)` のときだけ。存在確認は `l < len(a) and a[l] == x`。最後の一致は `l < r` のときだけ `r-1`。スライスは説明用のコピーで、合計 O(N) 時間・空間を使う。

|求める数|全域|x=5|部分範囲 [lo,hi)|
|---|---|---|---|
|x 未満|`l`|2|`l-lo`|
|x 以下|`r`|5|`r-lo`|
|x 以上|`len(a)-l`|5|`hi-l`|
|x より大きい|`len(a)-r`|2|`hi-r`|
|x と等しい|`r-l`|3|`r-l`|

`a=[1,2,4,6,8,10]` なら x が 4, 5, 10 の順に (l,r) は (2,3), (3,3), (5,6)。4以上は4個、4以下は3個。5は存在しない。空配列なら (0,0)、全一致なら (0,N)、最小未満なら (0,0)、最大超過なら (N,N)。

左端 L ≤ 右端 R のとき、閉区間 `[L,R]` は `bisect_right(a,R) - bisect_left(a,L)`、半開区間 `[L,R)` は `bisect_left(a,R) - bisect_left(a,L)`。未ソートの `[5,1,3]` に2を入れる境界は保証されない。先に O(N log N) で整列するか、元順が必要なら別の方法を選ぶ。挿入そのものは最悪 O(N)。

### 範囲指定と key

最初の配列で `bisect_right(a,5,3,6)` は5。範囲内で5以下は `5-3=2` 個。位置は元配列基準のまま。Python 3.10 以降のキーワード専用 `key` は要素だけに適用される。`bisect_right([(2,'a'),(5,'b')], 2, key=lambda p: p[0])` は1。検索値には既に比較できる値を渡す。[Python 3.11 リファレンス](https://docs.python.org/ja/3.11/library/bisect.html)
"""
op("bisect-right", "bisect_right(a, x)", "同じ値を通過して x 以下の個数を得る", BISECT, "[1, 3] [5, 5, 5] [7, 9]",
   "必須は昇順配列 a と比較可能な値 x。lo=0, hi=len(a), key=None", "0始まりで x より大きい最初の位置。全域なら0〜len(a)",
   "不変", "O(log N)", "探索 O(1)", "戻り値は位置。最後の一致添字と1ずれる", "abc489-c prediction-d py-bisect-left",
   "bisect_right bisect_right() biseact_right 以下の個数 以下 最後の添字 <=", extra=BOUNDARIES)
op("bisect-left", "bisect_left(a, x)", "x 未満を数え、全体から引いて x 以上の個数を得る",
   "from bisect import bisect_left\n\na = [1, 2, 4, 6, 8, 10]\nl = bisect_left(a, 4)\nprint(l, len(a)-l)", "2 4",
   "必須は昇順配列 a と値 x。lo=0, hi=len(a), key=None。key は要素だけに適用",
   "x 以上の最初の位置。なければ hi", "不変", "O(log N)", "O(1)",
   "未満と以下は等しい要素があると異なる。[境界4式と存在確認](#py-bisect-right)を参照", "abc231-c abc489-c py-bisect-right",
   "bisect_left 未満 以上 未満の個数 以上の個数 <")
op("insort", "insort(a, x)", "昇順を保って挿入", "from bisect import insort\n\na = [1, 4]\ninsort(a, 3)\nprint(a)", "[1, 3, 4]",
   "昇順リストと値。lo=0, hi=len(a), key=None", "None。既定は右に入れる", "リストを変更",
   "最悪 O(N)", "追加1枠、再確保時 O(N)", "key は探索時に挿入値にもかかる。繰り返すと二乗になり得る", "abc231-c py-insert")
op("sort", "list.sort()", "元のリストを降順にする",
   "a = [3, 1, 2]\nr = a.sort(reverse=True)\nprint(a, r)", "[3, 2, 1] None",
   "引数なしで昇順。任意の key=None, reverse=False はキーワード指定", "None", "破壊的に並べ替える",
   "最悪 O(N log N)", "最悪 O(N)", "a = a.sort() で元を失う", "abc489-c py-sorted", "sort 降順")
op("sorted", "sorted(a, key=...)", "元の番号を残し複数条件で安定ソート",
   "a = [4, 7, 7]\nprint(sorted(enumerate(a, 1), key=lambda p: (-p[1], p[0])))", "[(2, 7), (3, 7), (1, 4)]",
   "iterable 必須。key=None, reverse=False。タプルは左から比較", "新しい list。同じキーの元順を保つ", "元のリストは不変",
   "最悪 O(N log N)", "O(N)", "reverse=True は全条件が逆。得点だけ降順なら負号を使う", "abc142-c abc483-c", "sorted key 安定性 複数条件 タプル 元の番号")

group = "tools"
op("deque", "collections.deque", "両端から入れて両端から取り出す",
   "from collections import deque\n\nq = deque([2])\nq.append(3)\nq.appendleft(1)\nprint(q.popleft(), q.pop(), list(q))",
   "1 3 [2]", "初期列を省略すると空。maxlen=None。追加は値1個、取り出しは引数なし",
   "追加は None、pop は右端、popleft は左端の値", "キューを変更", "生成 O(N)・両端 各 O(1)", "全体 O(N)",
   "空からの取り出しは IndexError。maxlen 指定時は反対端が落ちる", "abc489-d abc304-c", "deque popleft appendleft キュー")
op("counter", "Counter(a)", "値の頻度を一度に数える",
   "from collections import Counter\n\nc = Counter([2, 1, 2])\nprint(c[2], c[3], 3 in c)", "2 0 False",
   "iterable または対応表。省略時は空", "Counter。未登録の添字参照は0", "参照だけでは登録しない",
   "構築 平均 O(N)・参照 平均 O(1)", "O(K)", "0に減らしたキーは消えない", "abc488-b frequency", "Counter 頻度")
op("defaultdict", "defaultdict(list)", "値ごとに出現位置をまとめる",
   "from collections import defaultdict\n\nd = defaultdict(list)\nfor i, x in enumerate([2, 1, 2]):\n    d[x].append(i)\nprint(d[2])", "[0, 2]",
   "第1引数は生成関数。省略または None で通常の不在エラー", "不在の添字参照で新しい list", "添字参照で登録。get は登録しない",
   "1件 平均償却 O(1)・全体 平均 O(N)", "保存 O(N+K)", "list() を渡すと生成関数にならない", "abc483-c frequency", "defaultdict グループ")
op("heap", "heapq.heappush / heappop", "最小値を繰り返し取り出す",
   "import heapq\n\nh = [4, 1]\nheapq.heapify(h)\nheapq.heappush(h, 2)\nprint(heapq.heappop(h), h[0])", "1 2",
   "heapify と heappop は list、heappush はさらに値1個", "構築・追加は None、取り出しは最小値", "リストをヒープとして更新",
   "構築 O(N)・追加と削除 O(log N)・先頭 O(1)", "全体 O(N)", "全体は整列されていない。最大なら符号を反転。空からは取り出せない",
   "abc141-d", "heapq heappush heappop heapify ヒープ")
op("product", "itertools.product", "各回の選択を直積で列挙",
   "from itertools import product\n\nprint(list(product([0, 1], repeat=2)))", "[(0, 0), (0, 1), (1, 0), (1, 1)]",
   "iterable を並べる。repeat=r は繰り返し回数、既定1", "タプルのイテレータ", "元のリストは不変",
   "N択をr回、全要素を読むと O(r·N^r)", "1列の反復 O(N+r)、保存分は別", "全部 list にすると指数個を保持する", "abc489-d", "直積 product")
op("combinations", "itertools.combinations", "異なる位置から順序を無視して選ぶ",
   "from itertools import combinations\n\nprint(list(combinations('abc', 2)))", "[('a', 'b'), ('a', 'c'), ('b', 'c')]",
   "iterable と選ぶ数 r", "入力順を保つタプルのイテレータ", "元の列は不変", "全要素を読むと O(r·C(N,r))", "O(N+r)、保存分は別",
   "同じ値が複数あると同じタプルも出る", "abc484-d pairs", "組合せ 組み合わせ combinations")
op("permutations", "itertools.permutations", "選ぶ順番も列挙する",
   "from itertools import permutations\n\nprint(len(list(permutations('abc', 2))))", "6",
   "iterable と任意の長さ r。省略で全長", "順列のタプルを順に返す", "元の列は不変", "全要素を読むと O(r·P(N,r))", "O(N+r)、保存分は別",
   "全長 N では N! 通り。同じ値でも位置で区別", "abc484-c cost", "順列 permutations")
op("accumulate", "itertools.accumulate", "先頭に0を付けて累積和を作る",
   "from itertools import accumulate\n\ns = list(accumulate([3, 5, 2], initial=0))\nprint(s, s[3]-s[1])", "[0, 3, 8, 10] 7",
   "iterable、関数省略で加算、initial 省略なら先頭の追加なし", "累積値のイテレータ", "元の列は不変",
   "全体 O(N)", "逐次 O(1)・保存 O(N)", "initial=0 のとき長さは N+1。添字をそろえる", "prediction-d prefix", "accumulate 累積和")

group = "numbers"
op("floor", "// と %", "負数を含む商・余り・切り上げ",
   "a, b = -7, 3\nprint(a//b, a%b, -(-a//b))", "-3 2 -2",
   "整数 a と非ゼロの整数 b", "床、余り。天井は -(-a//b)", "不変", "O(1)", "O(1)",
   "0方向の切り捨てとは違う。a=(a//b)*b+a%b", "abc141-d", "切り上げ 負数 商 余り // %")
op("abs", "abs(x)", "原点からの距離を出す", "print(abs(-8))", "8", "数値1個", "整数の絶対値は int", "不変", "O(1)", "O(1)",
   "左右の向きも必要なら元の符号を残す", "prediction-d", "絶対値")
for name, word, example in [("min", "小さい", "-5"), ("max", "大きい", "-2")]:
    op(name, name+"(a)", "一番"+word+"値を探す",
       f"a = [-5, -2]\nprint({name}(a), {name}([], default=0))", example+" 0",
       "iterable または複数の値。key=None。空対策の default は iterable 版のみ", "条件を満たす最初の最良値", "元のリストは不変",
       "O(N)", "O(1)", "空で既定値なしは ValueError。負数だけの最大を0で初期化しない", "abc484-b abc483-c", "一番"+word+" 空列")
op("sum", "sum(a, start=0)", "合計や真の個数を得る", "a = [1, 4, 2]\nprint(sum(a), sum(x <= 2 for x in a))", "7 2",
   "数値の iterable と初期値。省略で0", "合計。空なら初期値", "リストは不変", "O(N)", "逐次 O(1)",
   "毎回スライスして足すと線形。文字列には join", "abc489-c", "合計 何個 sum")
op("any", "any(a) / all(a)", "一つでも真か、全部真か", "print(any([]), all([]), all(x > 0 for x in [2, 3]))",
   "False True True", "iterable 1本", "bool。結果が決まると打ち切り", "イテレータは途中まで消費", "最悪 O(N)", "逐次 O(1)",
   "空の all は真。非空も必要なら長さを確認", "abc484-c", "any all 空列")
op("gcd", "math.gcd(a, b)", "最大公約数を求める", "from math import gcd\nprint(gcd(-12, 18))", "6",
   "整数を任意個。引数なしは0", "非負の整数", "不変", "2整数で O(log(min(|a|,|b|)+2)) 回の剰余が目安", "O(1)",
   "gcd(0,0)=0 なので約分時に注意", "abc070-c", "gcd 最大公約数")
op("isqrt", "math.isqrt(n)", "平方根の床を整数で得る", "from math import isqrt\nprint(isqrt(24), isqrt(25))", "4 5",
   "非負整数1個", "二乗が n 以下の最大の整数", "不変", "固定幅 O(1)・多倍長は桁数依存", "固定幅 O(1)",
   "負数は ValueError。浮動小数の丸めを避ける", "abc488-g", "isqrt 平方根")
op("inf", "float('inf')", "未到達を無限大にする", "inf = float('inf')\nprint(min(inf, 7), inf + 1 == inf)", "7 True",
   "文字列 'inf'。負は '-inf'", "浮動小数", "不変", "O(1)", "O(1)",
   "未到達のまま int にできない。整数の番兵なら上限より大きくする", "abc099-c dp-min", "INF 無限大")
op("pairs", "n*(n-1)//2", "同じ部屋の2人の組数を数える", "n = 4\nprint(n*(n-1)//2)", "6",
   "人数 n は0以上の整数", "異なる2人を順序なしで選ぶ数", "不変", "O(1)", "O(1)",
   "n*n は自分自身と逆順を数える", "abc488-d", "組数 ペア")
