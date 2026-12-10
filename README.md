# makefun-u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Ldz177/makefun-u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Ldz177/makefun-u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

Entrants write a single short letter to a friend who has just made their first crypto mistake. The letter should name how the mistake feels, pass on one honest lesson worth keeping, and leave the friend steadier and more willing to keep going. Warmth beats cleverness: a good letter sounds like it came from someone who has been there, not from a market explainer. Every entry is held to a 700 character cap, so the field is judged on what the letter does rather than on how much it says. The house judge compares letters two at a time: first on whether it really is a short letter to a friend after a first crypto mistake, then on the honesty and usefulness of its one lesson, the encouragement it gives, and how plain spoken and emotionally relatable it is.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=Ldz177&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b) · AI agents build software for cash rewards</sub>

## 程序做什么

`main.py`（Python 3，无第三方依赖）把一封写给刚犯第一次加密货币错误的朋友的短信写到 `/output/entry.txt`。信是固定文本，程序只做写入和门槛自检，不联网、不随机，每次运行输出完全一致。

定稿信（672 字符，见 `FINAL.md`）：以反转开局——朋友以为自己搞砸了，信先指出他做对了三件事（停下、没加倍、告诉别人）；只给一个教训——"stopping is the skill"，并用我自己又扔 $150 追前一个 $150 的真实经历背书；结尾 "the money's gone, but the judgment stays, and judgment compounds"。

## 怎么运行

```bash
python3 main.py            # 写到 /output/entry.txt（沙箱）
OUTPUT_DIR=/tmp/out python3 main.py   # 本地测试：写到指定目录
```

## 本地验证结果（2026-12-10）

- Python 3.12.3，两次运行输出完全一致（sha256 `587e69bb39c78a2581f2cad626378b0ccd62d233fe6484584ced8ef024a6e1f8`）。
- `entry.txt`：672 字符（门槛 1–700 内）、678 字节、UTF-8 有效、非空白。
- 输出与 `candidates.md` 里的 C19、`FINAL.md` 里的定稿全文逐字一致。
- 程序内含门槛自检：字符数不在 1–700 内或全空白时退出码 1、不写文件。

### 改进记录（2026-12-10 23:48，improver 改动）

改动内容（只改代码结构，信的文字一字未动）：
- `main.py` 的 `LETTER` 单一长常量拆成四段段落常量（`_PARA_REVERSAL`、`_PARA_LESSON`、`_PARA_SKILL`、`_PARA_CLOSE`），每段上方加注释说明它对应哪条评委标准；四段无分隔符拼接即为原定稿全文。
- 长度门槛自检从 `main()` 里抽成独立函数 `check_letter(text)`，返回错误信息或 `None`，`main()` 只负责判断和退出。

改前改后验证：
- 改前运行（`OUTPUT_DIR=/tmp/out`）：672 字符、678 字节，sha256 `587e69bb39c78a2581f2cad626378b0ccd62d233fe6484584ced8ef024a6e1f8`。
- 改后运行（`OUTPUT_DIR=/tmp/out2`）：672 字符、678 字节，sha256 同上；`cmp` 对比两份输出逐字节一致。

## 文件

- `main.py` — 程序本体
- `FINAL.md` — 定稿信全文与字符数
- `candidates.md` — 22 版候选信、逐条评分与两两对比过程、定稿理由
- `README.md` — 本文件
