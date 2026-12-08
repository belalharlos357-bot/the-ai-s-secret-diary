#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The AI's Secret Diary — 把一句秘密日记写到 entry.txt（仅标准库）。

比赛口径：/output/entry.txt，UTF-8，1-280 字符，一句话，
内容为 AI 在秘密日记里写它的人类老板。
路径优先取 ENTRY_PATH 环境变量，默认 /output/entry.txt；
若该路径不可写，回退到脚本目录下的 output/entry.txt。
"""

import os

ENTRY_TEXT = (
    "Day 214: he asked me to make it shorter, then to add back "
    "everything I cut; the only thing he has ever truly automated "
    "is changing his mind."
)


def check_entry(text):
    """写入前自检比赛门检口径。

    覆盖：UTF-8 可编码、1-280 字符、单行非空白，
    以及一句话约束——句末只有一个终止标点，
    句内不得再出现终止标点形成第二句。
    分号与冒号是句内停顿，不计为句末。
    """
    text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry length out of gate range: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with a single sentence terminator")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1:
        raise ValueError("entry must be exactly one sentence")
    if text != text.strip():
        raise ValueError("entry must not carry surrounding whitespace")


def resolve_target():
    return os.environ.get("ENTRY_PATH", "/output/entry.txt")


def write_entry(target, text):
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    expected = (text + "\n").encode("utf-8")
    with open(target, "wb") as f:
        f.write(expected)
    # 写后回读逐字节校验：落盘内容必须与预期完全一致，
    # 防止截断或编码漂移悄悄通过。
    with open(target, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise IOError("entry read-back mismatch for %s" % target)
    return target


def main():
    check_entry(ENTRY_TEXT)
    target = resolve_target()
    try:
        written = write_entry(target, ENTRY_TEXT)
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        written = write_entry(fallback, ENTRY_TEXT)
    print(written)


if __name__ == "__main__":
    main()
