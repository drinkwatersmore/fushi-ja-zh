[简体中文](README.md) · [English](README.en.md) · **日本語**

# 日中简明 · Fushi / Yomitan 用オフライン日中辞典

字幕の「調べといた」をそのまま引くと、「已经提前查过了」という中国語訳と、元の形「調べておいた」が分かります。**日中简明**は、日本語の語句を簡体字中国語で調べるための辞書です。Fushi での読書や字幕を使った日本語学習、Yomitan でのウェブ閲覧に使えます。

[![辞書 ZIP を入手](docs/assets/download-ja.svg)](https://github.com/drinkwatersmore/fushi-ja-zh/releases/download/v1.0.0/Fushi-JA-ZH.zip)

**[Fushi-JA-ZH.zip](https://github.com/drinkwatersmore/fushi-ja-zh/releases/download/v1.0.0/Fushi-JA-ZH.zip)** · [v1.0.0](https://github.com/drinkwatersmore/fushi-ja-zh/releases/tag/v1.0.0) · 15.4 MiB · [予備リンク](./Fushi-JA-ZH.zip?raw=true) · [検証値](SHA256SUMS) · [利用条件](LICENSE.md)

**ZIP は解凍せずに取り込んでください。** Yomitan v3 形式、全 359,633 件。本編は CC BY-SA 4.0、口語編は CC BY-NC-SA 4.0 です。**両方を含む ZIP は非営利目的に限り利用できます。**

## 字幕で見かける表現と中国語訳

| 種類 | 見出し | 読み | 訳語の抜粋 | 用例・元の形 |
| --- | --- | --- | --- | --- |
| 日常語 | 荷物 | にもつ | 行李、包裹 | 荷物が届いたよ。包裹到了。 |
| 動詞 | 食べる | たべる | 吃、靠……生活 | 絵を描いて食べている。我靠画画谋生。 |
| 会話 | 何してんの | なにしてんの | 在干嘛呀？ | 何をしているの |
| 縮約形 | 調べといた | しらべといた | 已经提前查过了 | 調べておいた |
| 縮約形 | 食べちゃった | たべちゃった | 吃掉了 | 食べてしまった |
| スラング | マジもん | まじもん | 真货、真家伙 | マジもんのウソつきだぞ。那家伙可是个不折不扣的骗子啊。 |

最初の 2 行は本編、残りの 4 行は口語編からの抜粋です。三角印があれば、開いてほかの語義や用例も確認できます。「じろじろ見る」のような表現は、動詞までまとめて選択してみてください。

## Fushi に日中辞書を取り込む

1. `Fushi-JA-ZH.zip` を保存します。**設定 → 辞書検索 → 辞書** でファイルからのインポートを選びます。バックアップの復元は別の機能です。
2. ZIP を選び、処理が終わったら、使用中のプロファイルで **日中简明·词汇与口语** を有効にします。必要に応じて表示順を調整します。
3. 結果が重複する場合は旧版の「日中简明」「日中简明·口语补充」「日中简明·口语扩充」を無効にします。音声ライブラリはそのまま使えます。
4. `食べる` と `マジもん` を引き、選択できる字幕でも試します。[Fushi の辞書ガイド](https://fushi.moe/faq/dictionaries.ja)もご覧ください。

## Yomitan で中国語訳を表示する

1. 拡張機能の歯車から **Settings** を開き、使用中のプロファイルの学習言語を Japanese にします。
2. **Dictionaries → Configure installed and enabled dictionaries → Import** から `Fushi-JA-ZH.zip` を選びます。コレクションの復元とは別の操作です。
3. 取り込み後に辞書を有効にし、表示順を設定します。ページを再読み込みして検索用のキーを押しながら語にカーソルを合わせるか、**Search** で `調べといた` を調べます。[Yomitan の使い方](https://yomitan.wiki/getting-started/)も参照してください。

## 収録範囲と元の辞書との違い

| v1.0.0 の集計項目 | 件数 |
| --- | ---: |
| 語彙・文法（第 1～45 ファイル） | 358,038 |
| 口語編（第 46 ファイル、動詞の縮約形 838 件とスラングの抄訳 360 件を含む） | 1,595 |
| 見出しと読みの組み合わせ | 359,633 |
| 異なる見出し表記 | 342,653 |
| 日中対訳例文の延べ表示数 | 69,926 |

本編では JMdict、Jitendex、greyindex の中国語版などをもとに、表記と読みが同じ項目の語義をまとめました。口語編では日本語の話し言葉やスラングを、字幕に現れる形で引けます。

[greyindex v2026.08.11-zh.4](https://github.com/greyindex/jitendex-yomitan-zh/releases/tag/v2026.08.11-zh.4) と各行の先頭項目をそのまま照合しました。共通の表記は **303,651**、本辞典だけにある表記は **39,002**、比較先だけにある表記は **113,693** です。口語編のうち「何してんの」「調べといた」など **1,575** 表記は比較先に同じ見出しがありません。文字種や大文字・小文字を区別した結果であり、語義の網羅性や訳の正確さは測っていません。

## よくある質問

### index.json が見つからないのはなぜですか？

Release の添付ファイル `Fushi-JA-ZH.zip` を選びます。直下に `index.json` があります。Source code (zip) や Code → Download ZIP を選んだ場合は、中の辞書 ZIP を取り出し、そのまま読み込んでください。

### 日本語の文章を丸ごと中国語に翻訳できますか？

単語や決まった言い回しを調べる辞書です。一部の訳語には機械翻訳を、縮約形の一部には規則による生成を使っています。スラングのニュアンスは前後の会話で確認してください。

### オフラインで使えますか？ 音声は付いていますか？

取り込み後はオフラインで引けます。仮名の読みはありますが、録音・挿絵・外部のアクセント表は付属しません。Fushi の「設定 → 辞書検索 → 音声ソースの管理」で別途設定できます。[発音の説明](https://fushi.moe/faq/word-audio.en)をご覧ください。

### JMdict 公式の日本語中国語辞典ですか？

JMdict や Jitendex などをもとに独自に編集しました。口語辞典として使いたい場合は、「何してんの」のように字幕の一部をそのまま引いてみてください。

### 旧 Yomichan でも使えますか？

Fushi と Yomitan 向けの Yomitan v3 形式です。旧 Yomichan での読み込みと折りたたみ表示は未確認です。

### 仕事や商品にそのまま使えますか？

セット全体は非営利目的に限ります。本編だけを利用する場合は CC BY-SA 4.0 と各出典の条件が適用され、口語編の非営利条件は引き継ぎません。再配布や改変の際は出典、ライセンス、変更内容を示してください。

## 検証・出典・連絡先

ファイルは 16,118,431 バイトです。Python 3.10 以上で [verify.py](verify.py) を実行すると、ハッシュ、構造、件数を検証できます。[比較スクリプト](compare_headwords.py)を実行するには、[対応する greyindex 版](https://github.com/greyindex/jitendex-yomitan-zh/releases/tag/v2026.08.11-zh.4)の辞書も保存してください。

```bash
python3 verify.py
python3 compare_headwords.py jitendex-yomitan-zh-full-review-dedup-20260927.zip
```

[JMdict / EDRDG](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project) · [Jitendex / Stephen Kraus](https://jitendex.org/) · [greyindex](https://github.com/greyindex/jitendex-yomitan-zh) · [Tatoeba](https://tatoeba.org/) · [Wes Robertson, Living Japanese Slang Dictionary](https://wesleycrobertson.wordpress.com/2022/06/19/living-japanese-slang-dictionary/) · [Selxo / Yomitan](https://github.com/TR-2012/yomitan-dictionaries)

[全出典とライセンス](LICENSE.md)および同梱の `LICENSE.txt`、`LICENSE-MAIN.txt`、`LICENSE-SPOKEN.txt`、`TATOEBA.txt` をご確認ください。独自に編集した辞書です。修正の提案は個人情報を除き、見出し・読み・訳語・修正案を [Issues](https://github.com/drinkwatersmore/fushi-ja-zh/issues) にお寄せください。
