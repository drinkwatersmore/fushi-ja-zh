# 数据来源与许可

本项目把两个独立分册装进同一个可导入的 ZIP。各分册保留各自的署名和许可。含口语分册的整包限非商业使用。单独取用主词库时，口语分册的非商业条件不扩展到主词库。

## 词汇与语法

`term_bank_1.json` 至 `term_bank_45.json` 以及简明版排版采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。完整署名与上游许可见 ZIP 内的 `LICENSE-MAIN.txt` 和 `TATOEBA.txt`。

- [JMdict](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project) © James William Breen and the Electronic Dictionary Research and Development Group。本分册使用其日语词汇与词义数据。参见 [EDRDG 使用条款](https://www.edrdg.org/edrdg/licence.html)。
- [Jitendex](https://jitendex.org/) © 2023–2026 Stephen Kraus，经 [greyindex/jitendex-yomitan-zh](https://github.com/greyindex/jitendex-yomitan-zh) 的简体中文版本整理。
- [Tatoeba](https://tatoeba.org/) 的日语例句经 JMdict 和 Jitendex 收录，采用 [CC BY 2.0 FR](https://creativecommons.org/licenses/by/2.0/fr/)。对应中文翻译来自 greyindex，原例句链接随包附上。
- 补充词汇与语法参考 [5945ggh/jamdict-cn](https://github.com/5945ggh/jamdict-cn)（MIT，原词典数据沿用其许可）、[lxl66566/Japanese-Chinese-thesaurus](https://github.com/lxl66566/Japanese-Chinese-thesaurus)（Unlicense）、[panda-pig/jlpt-grammar-cards](https://github.com/panda-pig/jlpt-grammar-cards)（MIT）。
- 整理涉及合并同一词头和读音下的义项、补充检索写法、中文标签、释义及例句、排版和删去音调数字。曾参考 Fushi 推荐包核对词头及读音。公开版未附原日文商业词典的释义、图像、音调表或音频。

## 口语

`term_bank_46.json` 采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)。转载和改编请署名、注明修改、保持相同许可并限于非商业用途。

- 360 条俚语选译及精简自 Wes Robertson（Scripting Japan）的 [Living Japanese Slang Dictionary](https://wesleycrobertson.wordpress.com/2022/06/19/living-japanese-slang-dictionary/)，使用 Selxo 转制的 [Yomitan 版本](https://github.com/TR-2012/yomitan-dictionaries)。对应词头清单见包内 `LICENSE-SPOKEN.txt`。
- 部分词头对照 [日本語俗語辞書](http://zokugo-dict.com/)（HTTP）核查写法，未复制其日语释义。日常对话、用法提示、示例和动词缩略形式另行整理。

## 校验工具

本仓库的 `verify.py` 和自写说明文字可按 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) 使用。引述的词典内容仍按所属分册的许可处理。

本项目由社区独立整理，与 Fushi 及各资料提供方无官方隶属关系。源项目和原作者未对本合集作出认可或担保。
