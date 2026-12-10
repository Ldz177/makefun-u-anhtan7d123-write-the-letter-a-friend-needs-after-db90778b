# Write the Letter a Friend Needs After Their First Crypto Mistake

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

## 文件

- `main.py` — 程序本体
- `FINAL.md` — 定稿信全文与字符数
- `candidates.md` — 22 版候选信、逐条评分与两两对比过程、定稿理由
- `README.md` — 本文件
