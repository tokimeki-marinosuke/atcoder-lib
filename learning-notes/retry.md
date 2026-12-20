# 解答を隠して再挑戦する

[大会別の振り返り](../catalog/reviews.md) · [困りごと索引](../problem-solving-index.md#complexity-and-correctness) · [過去問](../catalog/problems.md)

問題を読み、紙に「条件 → 素朴解 → 改善 → 計算量 → 反例」を書く。詰まったときだけ順にヒントを開く。翌日と1週間後に解き直すのは日程の提案。実際に取り組んだ日だけ記録しよう。

<a id="c"></a>

## ABC489 C　会議室

[問題を開く](https://atcoder.jp/contests/abc489/tasks/abc489_c)。各部屋に予約が1件。開始を含み、終了を含まない。質問ごとに会議中ずっと使える部屋数を求める。予約は増えない。端がちょうど一致する入力を左右1件ずつ自作しよう。

<details markdown="1">
<summary>ヒント1</summary>

会議より前に終わるか、会議が終わってから始まるかを考える。

</details>

<details markdown="1">
<summary>ヒント2</summary>

前の判定に使う予約の端はどちらか。後も同様に考え、両方を満たす部屋がないか調べる。

</details>

<details markdown="1">
<summary>ヒント3</summary>

終了列で S 以下、開始列で E 以上を数える。同じ時刻が複数ある例で左右の境界を試す。

</details>

[答え合わせに進む](../contests/ABC489-C.md)

<a id="d"></a>

## ABC489 D　プレゼント

[問題を開く](https://atcoder.jp/contests/abc489/tasks/abc489_d)。各自が自分の品か希望した他人の品を1つ取る。同じ品の重複を許さず、希望がかなう人数を最大化する。`[2,3,1,3,4]` を紙に描こう。

<details markdown="1">
<summary>ヒント1</summary>

誰も品5を希望しない。品5を受け取れるのは誰か。

</details>

<details markdown="1">
<summary>ヒント2</summary>

5が自分の品を取ると品4への希望が消える。次は4。ほかの何人分を書き直す必要があるか。

</details>

<details markdown="1">
<summary>ヒント3</summary>

希望者数が0になった人をキューに入れる。残り k 人の希望の総数と、各品に入る希望者数の下限を比べよう。

</details>

[答え合わせに進む](../contests/ABC489-D.md)

<a id="template"></a>

## 次の大会用の記入欄

事前に Python ファイルで Enter、Tab、記号入力、複数行の提案の有無、ローカル検索を試す。資料参照やAI利用の可否はその大会の規則を確認する。ここでは設定変更も問題の自動取得も行わない。

```text
大会名・参加／過去問練習
問題名・計算量・一言要約
本番で気づいたこと
止まった箇所
移動前のメモ（分かったこと／次に試す1手）
解説を読んでから分かったこと
次回の具体的な一手
復習記録（問題文／条件／素朴解／改善／計算量／反例）
```

|問題|再挑戦日|所要時間|ヒント有無|実際の結果|
|---|---|---|---|---|
|ABC489 C| | | | |
|ABC489 D| | | | |
| | | | | |
