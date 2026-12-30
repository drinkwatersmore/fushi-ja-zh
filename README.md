**简体中文** · [English](README.en.md) · [日本語](README.ja.md)

# 日中简明 · 词汇与口语｜Fushi / Yomitan 离线日汉词典

看日语字幕遇到「調べといた」，可以直接查到“已经提前查过了”，再对照完整说法「調べておいた」。日中简明是一部**日语 → 简体中文**的离线词典，适合在 Fushi 看字幕、读书，或用 Yomitan 查网页上的日语。

[![下载词典 ZIP](docs/assets/download-zh-Hans.svg)](https://github.com/drinkwatersmore/fushi-ja-zh/releases/download/v1.0.0/Fushi-JA-ZH.zip)

**[Fushi-JA-ZH.zip](https://github.com/drinkwatersmore/fushi-ja-zh/releases/download/v1.0.0/Fushi-JA-ZH.zip)** · [v1.0.0](https://github.com/drinkwatersmore/fushi-ja-zh/releases/tag/v1.0.0) · 15.4 MiB · [仓库备用下载](./Fushi-JA-ZH.zip?raw=true) · [校验值](SHA256SUMS) · [分册许可](LICENSE.md)

**下载后保留 ZIP，直接导入。** 共 359,633 条记录，格式为 Yomitan v3。主词库采用 CC BY-SA 4.0，口语分册采用 CC BY-NC-SA 4.0，**整包仅供非商业使用**。

## 日语字幕里，这些说法怎么查？

| 场景 | 输入 | 读音 | 中文释义摘录 | 例句或完整形式 |
| --- | --- | --- | --- | --- |
| 日常词汇 | 荷物 | にもつ | 行李、包裹 | 荷物が届いたよ。包裹到了。 |
| 常用动词 | 食べる | たべる | 吃、靠……生活 | 絵を描いて食べている。我靠画画谋生。 |
| 口语 | 何してんの | なにしてんの | 在干嘛呀？ | 何をしているの |
| 省略表达 | 調べといた | しらべといた | 已经提前查过了 | 調べておいた |
| 动词缩略 | 食べちゃった | たべちゃった | 吃掉了 | 食べてしまった |
| 俚语 | マジもん | まじもん | 真货、真家伙 | マジもんのウソつきだぞ。那家伙可是个不折不扣的骗子啊。 |

示例取自 v1.0.0。前两行来自主词库，其余四行来自口语分册，详见[分册许可](LICENSE.md)。在支持折叠的界面里，点开小三角可看更多释义或例句。遇到「じろじろ見る」，连起来查能看到“盯着看、上下打量”。

## Fushi 词典怎么导入？

1. 保存上方 `Fushi-JA-ZH.zip`。在 Fushi 打开**设置 → 查词 → 词典管理**，选“从文件导入”。“导入备份”用于另一类文件。
2. 选择原 ZIP，等后台导入结束。在当前配置中启用 **日中简明·词汇与口语**，需要时调高显示顺序。
3. 若同时装有旧版「日中简明」「日中简明·口语补充」或「日中简明·口语扩充」，可先停用旧词典，原音频库保留。
4. 在查词页分别试 `食べる` 和 `マジもん`，再点选一段可选中的日语字幕。详见 [Fushi 导入说明](https://fushi.moe/faq/dictionaries)。

## 如何安装 Yomitan 中文词典？

1. 打开浏览器的 Yomitan 扩展，点齿轮进入 **Settings**，确认当前配置的学习语言为 Japanese。
2. 在 **Dictionaries → Configure installed and enabled dictionaries → Import** 中选择 `Fushi-JA-ZH.zip`。不要选导入整个词典集合的入口。
3. 等导入结束，勾选词典并按需排序。刷新日语网页，按当前扫描快捷键悬停查词，也可在扩展的 **Search** 中输入 `調べといた`。详见 [Yomitan 入门](https://yomitan.wiki/getting-started/)。

## 收录规模与上游对比

| v1.0.0 的统计口径 | 数量 |
| --- | ---: |
| 词汇与语法（第 1–45 库） | 358,038 |
| 口语（第 46 库，含 838 条动词缩略、360 条俚语选译） | 1,595 |
| 记录合计，按词头与读音计 | 359,633 |
| 不同词头写法 | 342,653 |
| 日中例句展示次数，含重复展示 | 69,926 |

主词库在 JMdict、Jitendex 和 greyindex 中文版等资料上合并同写法、同读音的义项，补充语法与检索写法。口语分册独立编排，适合按听到的形式查日语口语和俚语。

与 [greyindex v2026.08.11-zh.4](https://github.com/greyindex/jitendex-yomitan-zh/releases/tag/v2026.08.11-zh.4) 逐个比较 `term_bank_*.json` 的首列原文，不合并假名、汉字或大小写变体。两包共有 **303,651** 种写法，仅日中简明有 **39,002** 种，仅上游有 **113,693** 种。口语分册有 **1,575** 种写法在该上游包中找不到同形词头，例如「何してんの」「調べといた」。这些差异不能用来判断词义覆盖率或翻译准确率。

## 常见问题

### 日汉词典 ZIP 下载后提示缺少 index.json，怎么办？

请从 Release 附件下载 `Fushi-JA-ZH.zip`，根目录应有 `index.json`。GitHub 的 Source code (zip) 和 Code → Download ZIP 都是仓库源码包。已下载源码包时，可从里面取出词典 ZIP，保留内层压缩包再导入。

### 能把整句日语翻译成中文吗？

它按词头和固定表达查词，适合对照读音、例句和语境。长句请先选中一个词组。部分释义来自机器翻译，部分缩略形式由规则生成，俚语语气要结合上下文判断。

### 导入后可以离线用吗？为什么没有发音？

词条可离线查。包内有假名读音，未附录音、插图或第三方音调表。Fushi 的发音请在“设置 → 查词 → 管理音频来源”单独配置，参见[发音说明](https://fushi.moe/faq/word-audio.en)。

### 这本日中词典是官方的 JMdict 中文版吗？

这是独立整理的日语词典。主词库使用 JMdict 和 Jitendex 等资料，另附口语分册。想找日语口语词典时，可用「何してんの」这样的原句片段试查。

### 搜到的 Yomichan 词典和这个 ZIP 一样吗？

本包按 Yomitan v3 格式制作，文档面向 Fushi 与 Yomitan。旧版 Yomichan 的导入和折叠显示未验证。

### 日语中文词库可以商用吗？

含口语分册的整包仅供非商业使用。单独使用主词库时，依照 CC BY-SA 4.0 和各来源条款处理，口语分册的非商业限制不延伸到独立主词库。转载和改编时请保留相应署名、许可及修改说明。

## 校验、来源与反馈

文件大小为 16,118,431 字节。将仓库文件保存在同一目录，用 Python 3.10+ 运行 [verify.py](verify.py) 检查 SHA-256、ZIP、词条结构和统计值。用[词头对比脚本](compare_headwords.py)复算差异时，另从 [greyindex 的对应版本](https://github.com/greyindex/jitendex-yomitan-zh/releases/tag/v2026.08.11-zh.4)下载词典附件。

```bash
python3 verify.py
python3 compare_headwords.py jitendex-yomitan-zh-full-review-dedup-20260927.zip
```

[JMdict / EDRDG](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project) · [Jitendex / Stephen Kraus](https://jitendex.org/) · [greyindex](https://github.com/greyindex/jitendex-yomitan-zh) · [Tatoeba](https://tatoeba.org/) · [Wes Robertson, Living Japanese Slang Dictionary](https://wesleycrobertson.wordpress.com/2022/06/19/living-japanese-slang-dictionary/) · [Selxo / Yomitan](https://github.com/TR-2012/yomitan-dictionaries)

[完整来源与许可](LICENSE.md)列出其他词库及上游条款。包内另附 `LICENSE.txt`、`LICENSE-MAIN.txt`、`LICENSE-SPOKEN.txt` 和 `TATOEBA.txt`。本项目独立整理。发现误译，请在 [Issues](https://github.com/drinkwatersmore/fushi-ja-zh/issues) 提供词头、读音、当前释义和建议，隐去私人信息。
