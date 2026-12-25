# 値から現在の添字を逆引きする / swap

<a id="current-positions"></a>

## 値から現在の添字を逆引きする

`a[i]` は添字（index）から値を引きます。重複がない列では、値から位置を引く逆引き辞書を作れます。

```python
a = [30, 10, 20]
pos = {value: i for i, value in enumerate(a)}
print(pos[10])  # 1
print(pos[30])  # 0
```

内包表記を展開すると、各位置で値をキーとして登録するループになります。

```python
pos = {}
for i in range(len(a)):
    pos[a[i]] = i
```

値が1〜Nの順列なら `pos = [0] * (len(a) + 1)` と初期化して、同じループで逆引きリストを作れます。負数や巨大で疎な値には辞書を使います。

<a id="swap-operation"></a>

### 2要素の交換（swap）と位置の更新

`a[i], a[j] = a[j], a[i]` で2要素を交換します。逆引きも使うときは、交換前の値をキーにして行き先を記録します。

```python
pos[a[i]] = j
pos[a[j]] = i
a[i], a[j] = a[j], a[i]
```

交換前なら `a[i]` がこれから `j` に移る値です。同じコードを交換後に実行すると、位置が逆になります。

<a id="duplicate-positions"></a>

### 重複する値の位置を集合で持つ

```python
from collections import defaultdict

a = [2, 1, 2]
pos = defaultdict(set)
for i, value in enumerate(a):
    pos[value].add(i)

value = 2
if pos[value]:
    i = next(iter(pos[value]))
    pos[value].remove(i)
    pos[value].add(i)
```

`add` は位置の登録、`remove` は登録済みの位置の削除です。任意の1か所を取得する際は集合が空でないことを確認します。添字順に取り出したい場合は別途順序を管理します。[数列の並べ替え・最小交換回数](swap-sorting.md)

[解法一覧](../catalog/methods.md) · [Python](../catalog/python.md) · [困りごと索引](../problem-solving-index.md#search-and-choice) · [トップ](../README.md)
