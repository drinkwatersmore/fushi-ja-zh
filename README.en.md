[简体中文](README.md) · **English** · [日本語](README.ja.md)

# 日中简明 · Japanese to Chinese Dictionary for Fushi and Yomitan

Reading Japanese subtitles and stuck on 調べといた? Look it up as written to see “已经提前查过了” and the full form 調べておいた. **日中简明** is an offline Japanese–Simplified Chinese dictionary for Fushi readers and Yomitan users. Definitions are in Chinese.

[![Download ZIP](docs/assets/download-en.svg)](https://github.com/drinkwatersmore/fushi-ja-zh/releases/download/v1.0.0/Fushi-JA-ZH.zip)

**[Fushi-JA-ZH.zip](https://github.com/drinkwatersmore/fushi-ja-zh/releases/download/v1.0.0/Fushi-JA-ZH.zip)** · [v1.0.0](https://github.com/drinkwatersmore/fushi-ja-zh/releases/tag/v1.0.0) · 15.4 MiB · [Mirror](./Fushi-JA-ZH.zip?raw=true) · [Checksum](SHA256SUMS) · [Licenses](LICENSE.md)

**Import the ZIP as downloaded.** Yomitan v3 · 359,633 records. The main dictionary uses CC BY-SA 4.0 and the spoken supplement uses CC BY-NC-SA 4.0. **The combined ZIP is for noncommercial use only.**

## Japanese vocabulary in context

| Use | Look up | Reading | Chinese gloss | Context or full form |
| --- | --- | --- | --- | --- |
| Everyday word | 荷物 | にもつ | 行李、包裹 | 荷物が届いたよ。包裹到了。 |
| Verb | 食べる | たべる | 吃、靠……生活 | 絵を描いて食べている。我靠画画谋生。 |
| Conversation | 何してんの | なにしてんの | 在干嘛呀？ | 何をしているの |
| Contraction | 調べといた | しらべといた | 已经提前查过了 | 調べておいた |
| Contraction | 食べちゃった | たべちゃった | 吃掉了 | 食べてしまった |
| Slang | マジもん | まじもん | 真货、真家伙 | マジもんのウソつきだぞ。那家伙可是个不折不扣的骗子啊。 |

The first two excerpts come from the main dictionary and the rest from the spoken supplement. Expand the disclosure triangle where available to see more senses and examples. For a phrase like じろじろ見る, try selecting the whole expression.

## Import the dictionary into Fushi

1. Save `Fushi-JA-ZH.zip`. Go to **Settings → Lookup → Dictionaries** and import from a file. The backup importer expects a different file type.
2. Select the original ZIP and let the background import finish. Enable **日中简明·词汇与口语** in the active profile and adjust its order if needed.
3. Disable overlapping editions (日中简明, 日中简明·口语补充 or 日中简明·口语扩充) if results appear twice. Keep your existing audio sources.
4. Look up `食べる` and `マジもん`, then select a word in a Japanese subtitle. See the [Fushi dictionary guide](https://fushi.moe/faq/dictionaries.en).

## Install the Yomitan Chinese dictionary

1. Open the extension, click the gear to enter **Settings**, and set Japanese as the language for the active profile.
2. Under **Dictionaries → Configure installed and enabled dictionaries → Import**, select `Fushi-JA-ZH.zip`. The collection importer is for backups.
3. Wait for completion, check the dictionary and set its priority. Refresh your page and hover with your scan modifier, or use **Search** to try `調べといた`. See [Getting started with Yomitan](https://yomitan.wiki/getting-started/).

## What's different from the upstream dictionary?

| v1.0.0 measure | Count |
| --- | ---: |
| Vocabulary and grammar, banks 1–45 | 358,038 |
| Spoken supplement, bank 46, including 838 verb contractions and 360 slang adaptations | 1,595 |
| Records by spelling and reading | 359,633 |
| Distinct headword spellings | 342,653 |
| Japanese–Chinese example appearances, including repeats | 69,926 |

The main volume combines readings and senses from JMdict, Jitendex, greyindex’s Chinese edition and other sources, grouping senses by spelling and reading. The separate spoken volume adds colloquial lookup forms for subtitle readers.

Comparing the first field of each term row against [greyindex v2026.08.11-zh.4](https://github.com/greyindex/jitendex-yomitan-zh/releases/tag/v2026.08.11-zh.4) gives **303,651** shared spellings, **39,002** found only here and **113,693** found only upstream. Of the spoken spellings, **1,575** have no exact match upstream, including 何してんの and 調べといた. We preserve script and case. This measures lookup strings only. It says nothing about translation accuracy or the number of meanings.

## FAQ

### Why is index.json missing when I import the ZIP?

Select `Fushi-JA-ZH.zip` in the release assets. The dictionary has `index.json` at the root. If you chose Source code (zip) or Code → Download ZIP, extract the inner dictionary ZIP and import it intact.

### Can I translate full sentences from Japanese to Chinese?

Look up individual words or set phrases in context. Some glosses are machine translated and some contractions are rule-generated. Check the tone of slang against the surrounding dialogue.

### Can I look up words offline? Where is the audio?

Yes, after import. Kana readings are included. Recordings, illustrations and third-party pitch tables are separate. In Fushi, use Settings → Lookup → Manage audio sources. See [word audio](https://fushi.moe/faq/word-audio.en).

### Is this an official JMdict Chinese edition?

This is an independent compilation. It draws on JMdict and Jitendex, with additional Japanese learning resources for grammar, colloquial speech and slang.

### Will this work as a Yomichan dictionary?

The file follows Yomitan v3 and targets Fushi and Yomitan. Import and expandable entries have not been verified with legacy Yomichan.

### Can I redistribute the combined archive commercially?

The combined package is for noncommercial use only. The main dictionary used separately retains CC BY-SA 4.0 and the original source terms. Keep the appropriate credits, licenses and change notices for each part.

## Verification, credits and feedback

The ZIP is 16,118,431 bytes. With Python 3.10+ in the repository directory, run [verify.py](verify.py) for the checksum, ZIP structure and counts. To run the [comparison script](compare_headwords.py), also download the dictionary asset from the [matching greyindex release](https://github.com/greyindex/jitendex-yomitan-zh/releases/tag/v2026.08.11-zh.4).

```bash
python3 verify.py
python3 compare_headwords.py jitendex-yomitan-zh-full-review-dedup-20260927.zip
```

[JMdict / EDRDG](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project) · [Jitendex / Stephen Kraus](https://jitendex.org/) · [greyindex](https://github.com/greyindex/jitendex-yomitan-zh) · [Tatoeba](https://tatoeba.org/) · [Wes Robertson, Living Japanese Slang Dictionary](https://wesleycrobertson.wordpress.com/2022/06/19/living-japanese-slang-dictionary/) · [Selxo / Yomitan](https://github.com/TR-2012/yomitan-dictionaries)

See [all sources and terms](LICENSE.md) and the archive’s `LICENSE.txt`, `LICENSE-MAIN.txt`, `LICENSE-SPOKEN.txt` and `TATOEBA.txt`. This is an independent compilation. For corrections, include the headword, reading, current gloss and suggestion in [Issues](https://github.com/drinkwatersmore/fushi-ja-zh/issues). Omit private text.
