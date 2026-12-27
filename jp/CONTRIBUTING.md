# 読みを寄せる

[English](../CONTRIBUTING.md) · [日本語](CONTRIBUTING.md)

**公開前に**　本人・利用者・所属組織・第三者の個人情報や機密、非公開の会話・指示・認証情報は研究にも投稿にも使わないでください。公開可能な資料か架空例を使い、投稿権限がなければ下書きまでにします。

[研究索引](research/README.md)から先行研究を追えます。独立に試すなら、先に自分の読みを記録してください。

[作例](examples/nine.md)から一行選び、[Discussions](https://github.com/Y-Kato/KWorld_KOTO/discussions) に、そこから浮かんだ情景を書いてみてください。日本語でも英語でも歓迎します。

- KOTO文をそのまま引用し、読んだ版を添えてください。
- まず、あなたの読みを。そのあとに、手掛かりにした記号と、自分で補ったものを書き添えてください。
- 二つの読みが食い違ったら、どこで分かれたかを教えてください。もう一つの読みが、いちばんの発見になることがあります。

[初見の実験](trial/README.md)では、解説を読む前に最初の返答を保存します。[記録用紙](trial/record.md)を使い、共有する前に個人情報などを取り除いてください。

## 共有先の選び方

- 同じ構造から異なる物語が生まれたときや、読みの違いを考察したいときは [Discussions](https://github.com/Y-Kato/KWorld_KOTO/discussions) へ。一連の探究は[探究録](journal/README.md)に残せます。
- 同じ記号列から[記法](docs/02-notation.md)上、複数の構造が成立する場合は、最小限の作例と各構造を [Issue](https://github.com/Y-Kato/KWorld_KOTO/issues/new?template=research.yml) に書いてください。意図された開放性の可能性もあります。新しい記号の案は不要です。
- 既存の合成で表せない区別は[基本関係提案Issue](https://github.com/Y-Kato/KWorld_KOTO/issues/new?template=basic_relation.md)へ。
- 仕様とツールの動作が違うときは[不具合報告](https://github.com/Y-Kato/KWorld_KOTO/issues/new?template=tool_bug.md)に版、入力、実際の出力、該当する規則を添えてください。具体的な修正案は [Pull Request](https://github.com/Y-Kato/KWorld_KOTO/compare) へ。

**KOTOの仕様がツールを定義します。** ツールは記述されたものを示します。開放形は、それだけで完成した作品にもなります。v1.0の範囲外に、新しい記述方法が見つかるかもしれません。独自の翻訳実験も歓迎します。読みの正解をツールが決めることはありません。

## 変更を提案する

<a id="basic-relations"></a>

### 基本関係が足りないと感じたら

[基本関係のIssueを開く](https://github.com/Y-Kato/KWorld_KOTO/issues/new?template=basic_relation.md)。記号の候補は後からで構いません。日本語か英語で、次の三点から始められます。

1. **区別したい二例**　概念と条件をなるべくそろえ、何だけが違うのかを書きます。
2. **試した合成**　読んだ版と、各例に最も近いKOTO文を示します。向き、修飾、入れ子を変えるとどうなりますか。
3. **残った差**　その差を示す記号はどこにありますか。概念名や読み手の常識に答えを預けていませんか。

たとえば「親子が離れ、親の選好が強まる」と「離れたことが、親の選好の強まりに作用する」。前者の `親きり子` は二つの変化を重ねます。後者の `わ親き子をはわ親り子を` は、変化の間の作用まで示します。この場合は合成で区別できるので、新しい基本記号は不要です。前者は作用の有無を保留しています。

すべての合成を試し尽くした証明は不要です。別の合成を思いついた人は、同じ二例で返信してください。区別できた場合は作例として残せます。読みの違いは[Discussions](https://github.com/Y-Kato/KWorld_KOTO/discussions)でも歓迎します。

### 仕様変更のPR

区別が残る場合は、関連Issueか上の三点をPRに添え、最小限の規則案、対象とする次版、既存作品への影響を示してください。文書は英語版と対応する `jp/` の日本語版を一緒に更新し、記号・順序・句読点を保ちます。基本表や用例を変更した場合は [構造の検査](tools/README.md)（`check_core.py`、`koto_lint.py --selftest`、`check_examples.py`）の結果も添えてください。誤字修正や作品の投稿には基本関係の検討は不要です。

## 探究録に残す

[手順](journal/README.md)を参考に[雛形](journal/TEMPLATE.md)をコピーし、仮の短い名前で `journal/entries/` と `jp/journal/entries/` に同名のMarkdownファイルを置きます。掲載時に管理者が両言語で共通の番号を割り当て、両方の[目録](journal/INDEX.md)を更新します。J0000 は「次なる神への贈り物」のための予約です。

公開してよい名前と原文だけを使い、AIの役割、引用元、自作部分の利用条件を記してください。翻訳では応答の原文を残し、訳を区別します。外部作品はリンクだけでも歓迎します。

仕様や手引きなどへの寄稿は [CC BY 4.0](LICENSE) で共有できる内容にしてください。探究録の作品の条件は作者が決めます。

[KOTOに戻る](README.md)
