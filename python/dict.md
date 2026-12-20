# 辞書と集合

<!-- scripts/catalog.py で生成。編集元は scripts/library/ -->

[Python操作表](../catalog/python.md) · [困りごと索引](../problem-solving-index.md) · [トップ](../README.md)

Python 3.11。N は要素数、K は異なるキー数、L は文字数。時間は通常の整数・キーでの目安。空間は操作に必要な追加分を中心に示し、元の列を保持すればその分も必要です。

<a id="py-dict"></a>

## d[key] = value

**辞書に追加・更新する**

```python
d = {}
d["赤"] = 2
d["赤"] += 1
print(d.get("青", 0))
print("青" in d)
d["青"] = d.get("青", 0) + 1
for key, value in d.items():
    print(key, value)
```

実行結果

```text
0
False
赤 3
青 1
```

- 引数　キーはハッシュ可能な値。値は任意。{} または dict() で空
- 戻り値・添字　代入文に返り値はない。d[key] は保存した値
- 元の値　新規登録または上書き
- 時間　1件 平均 O(1)・全走査 O(K)。空間　追加1件、全体 O(K)
- 失敗例　未登録を直接読むと KeyError。list は変更可能でハッシュできない。要素もハッシュ可能なら tuple にする

入力 N 個が全部同じなら異なるキー K は1。辞書が持つのは K 件。`d.update({'赤': 9})` なら既存値も上書きし、追加した項目数に比例する平均時間がかかる。

[ABC213 C　Reorder Cards](../contests/ABC213-C.md)（O(N log N)・残った座標を元の順で出す） · [種類ごとの数](../learning-notes/basics.md#frequency)（平均 O(N)・同じ入力で配列・辞書・Counterを比較） · [`dict.get(key, default)`](dict.md#py-get)（平均 O(1)・キーがないときだけ既定値を返す）

[操作表へ戻る](../catalog/python.md)

<a id="py-get"></a>

## dict.get(key, default)

**キーがないときだけ既定値を返す**

```python
d = {'赤': 0}
print(d.get('青', 5), d.get('赤', 5), d)
```

実行結果

```text
5 0 {'赤': 0}
```

- 引数　必須はキー。default 省略で None
- 戻り値・添字　登録値または既定値
- 元の値　登録しない
- 時間　平均 O(1)。空間　O(1)
- 失敗例　値0も有効。if d.get(k) で存在を判定しない。集計なら d[k] = d.get(k, 0) + 1

[種類ごとの数](../learning-notes/basics.md#frequency)（平均 O(N)・同じ入力で配列・辞書・Counterを比較） · [ABC488 F　Visible Numbers](../catalog/notes.md#abc488-f)（平均 O(N)・見える種類数の二乗の期待値） · [`d[key] = value`](dict.md#py-dict)（1件 平均 O(1)・全走査 O(K)・辞書に追加・更新する） · [`dict.setdefault(key, default)`](dict.md#py-setdefault)（1回 平均 O(1)・辞書に未登録なら追加しリストに集める）

[操作表へ戻る](../catalog/python.md)

<a id="py-setdefault"></a>

## dict.setdefault(key, default)

**辞書に未登録なら追加しリストに集める**

```python
d = {}
for v in [4, 6]:
    d.setdefault('赤', []).append(v)
print(d)
```

実行結果

```text
{'赤': [4, 6]}
```

- 引数　キー必須。default は省略で None
- 戻り値・添字　既存値または新規登録した値
- 元の値　既存キーを上書きしない
- 時間　1回 平均 O(1)。空間　新規1枠＋値
- 失敗例　既存値が数なら append できない。既定値の式は毎回評価される

[ABC483 C　Second Choice Election](../contests/ABC483-C.md)（O(N+M)・候補ごとの当選者） · [`defaultdict(list)`](tools.md#py-defaultdict)（1件 平均償却 O(1)・全体 平均 O(N)・値ごとに出現位置をまとめる）

[操作表へ戻る](../catalog/python.md)

<a id="py-in"></a>

## key in d

**キーが存在するか確認**

```python
d = {'a': 0}
print('a' in d, 0 in d, 0 in d.values())
```

実行結果

```text
True False True
```

- 引数　キーと辞書
- 戻り値・添字　bool
- 元の値　不変
- 時間　キー 平均 O(1)・値 O(K)。空間　O(1)
- 失敗例　辞書をそのまま調べるとキーが対象。list の in は O(N)

[ABC488 B　Abstract](../catalog/notes.md#abc488-b)（平均 O(N)・各文字を一度だけ出力）

[操作表へ戻る](../catalog/python.md)

<a id="py-items"></a>

## dict.items()

**辞書のキーと値を一緒に回す**

```python
d = {'a': 1, 'b': 2}
for k, v in d.items():
    print(k, v)
```

実行結果

```text
a 1
b 2
```

- 引数　引数なし。keys() はキー、values() は値
- 戻り値・添字　挿入順のビュー。要素は (キー, 値)
- 元の値　走査だけなら不変
- 時間　生成 O(1)・走査 O(K)。空間　ビュー O(1)
- 失敗例　走査中の追加・削除は RuntimeError の元。消すなら list(d) のコピーを回す

[ABC488 F　Visible Numbers](../catalog/notes.md#abc488-f)（平均 O(N)・見える種類数の二乗の期待値）

[操作表へ戻る](../catalog/python.md)

<a id="py-dict-pop"></a>

## dict.pop(key) / del

**キーを削除する**

```python
d = {'a': 1, 'b': 2}
print(d.pop('a'), d.pop('c', 0))
del d['b']
print(d)
```

実行結果

```text
1 0
{}
```

- 引数　キー。pop のみ任意の不在時の値
- 戻り値・添字　pop は削除値、不在なら指定値。del は文
- 元の値　該当キーを削除
- 時間　平均 O(1)。空間　O(1)
- 失敗例　既定値なしで不在なら両方 KeyError

[ABC488 F　Visible Numbers](../catalog/notes.md#abc488-f)（平均 O(N)・見える種類数の二乗の期待値）

[操作表へ戻る](../catalog/python.md)

<a id="py-set"></a>

## set(a) / set.add(x)

**重複を消して登録・存在確認**

```python
s = set([1, 1, 3])
s.add(2)
print(2 in s, len(s))
```

実行結果

```text
True 3
```

- 引数　set は iterable を省略可。add はハッシュ可能な値1個
- 戻り値・添字　集合、add は None
- 元の値　add は同じ集合を更新
- 時間　生成 平均 O(N)・追加 平均 O(1)。空間　O(K)
- 失敗例　{} は辞書。個数や元の順番が必要なら集合だけでは足りない

[ABC488 B　Abstract](../catalog/notes.md#abc488-b)（平均 O(N)・各文字を一度だけ出力）

[操作表へ戻る](../catalog/python.md)

<a id="py-discard"></a>

## set.discard(x)

**なくても安全に消す**

```python
s = {1}
s.discard(2)
s.remove(1)
print(s)
```

実行結果

```text
set()
```

- 引数　値1個
- 戻り値・添字　None
- 元の値　存在すれば削除
- 時間　平均 O(1)。空間　O(1)
- 失敗例　set.remove は不在で KeyError

[ABC487 D　Two stamps](../catalog/notes.md#abc487-d)（平均 O(N+M)・目標集合を作れるか）

[操作表へ戻る](../catalog/python.md)

<a id="py-union"></a>

## 集合の和・積・差

**共通・片方だけの要素を得る**

```python
a, b = {1, 2}, {2, 3}
print(len(a | b), a & b, a - b)
```

実行結果

```text
3 {2} {1}
```

- 引数　左右に集合。大きさ N, M
- 戻り値・添字　新しい set。順に和・共通・左のみ
- 元の値　元は不変
- 時間　平均 和 O(N+M)・積 O(min(N,M))・差 O(N)。空間　結果の件数分
- 失敗例　差は左右が逆なら結果も違う

[ABC487 D　Two stamps](../catalog/notes.md#abc487-d)（平均 O(N+M)・目標集合を作れるか）

[操作表へ戻る](../catalog/python.md)
