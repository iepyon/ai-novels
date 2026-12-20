#!/usr/bin/env python3
"""作品の字数を章ごとに数える。依存なし。

  python3 scripts/stats.py <slug> [...]

数えるもの：<main> の中の段落（<p>・<li>・<blockquote>・<dd>）の文字数（空白を除く）。
図（<figure>・<svg>）、目次（<nav>）、footer、script/style は数えない。
<details>（解説・付録）の中は「付録」として別に数える。
章の区切りは <h2>。<h2> がない作品は全体を1つにまとめる。
「会話」は、「 で始まる段落と class="talk" の段落。
圧縮や配分の相談（「約9,000字に」「前半7章：後半3章」）の前後で使う。
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"figure", "svg", "nav", "footer", "script", "style", "header"}
BLOCK = {"p", "li", "blockquote", "dd"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}


class Counter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []            # 開いているタグ名
        self.chapters = [["（章見出しの前）", 0, 0, 0]]  # [見出し, 本文字数, 会話字数, 段落数]
        self.appendix = 0
        self.h2 = None
        self.buf = None            # いま数えている段落のテキスト
        self.buf_talk = False

    def inside(self, names):
        return any(t in names for t in self.stack)

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        self.stack.append(tag)
        if not self.inside({"main"}) or self.inside(SKIP):
            return
        if tag == "h2" and not self.inside({"details"}):
            self.h2 = ""
        elif tag in BLOCK and self.buf is None:
            self.buf = ""
            self.buf_talk = "talk" in (dict(attrs).get("class") or "").split()

    def handle_endtag(self, tag):
        if tag in VOID or tag not in self.stack:
            return
        if tag == "h2" and self.h2 is not None:
            self.chapters.append([re.sub(r"\s+", " ", self.h2).strip(), 0, 0, 0])
            self.h2 = None
        elif tag in BLOCK and self.buf is not None and self.stack[-1] == tag:
            n = len(re.sub(r"\s", "", self.buf))
            if n:
                if self.inside({"details"}):
                    self.appendix += n
                else:
                    ch = self.chapters[-1]
                    ch[1] += n
                    ch[3] += 1
                    if self.buf_talk or self.buf.lstrip().startswith("「"):
                        ch[2] += n
            self.buf = None
        while self.stack:
            if self.stack.pop() == tag:
                break

    def handle_data(self, data):
        if self.h2 is not None:
            self.h2 += data
        elif self.buf is not None and not self.inside(SKIP):
            self.buf += data


def report(slug):
    path = ROOT / slug / "index.html"
    if not path.exists():
        sys.exit(f"作品フォルダが見つからない: {slug}")
    c = Counter()
    c.feed(path.read_text(encoding="utf-8"))
    chapters = [ch for ch in c.chapters if ch[1] or ch[0] != "（章見出しの前）"]
    total = sum(ch[1] for ch in chapters)
    talk = sum(ch[2] for ch in chapters)
    print(f"■ {slug}")
    for title, n, t, paras in chapters:
        bar = "█" * round(40 * n / max(1, max(ch[1] for ch in chapters)))
        print(f"  {n:>6,}字  会話{(t / n * 100 if n else 0):>3.0f}%  {paras:>3}段落  {bar}  {title[:30]}")
    print(f"  本文 計 {total:,}字（会話 {talk / max(1, total) * 100:.0f}%）、{len(chapters)}区分")
    if c.appendix:
        print(f"  解説・付録（<details>） {c.appendix:,}字")
    print()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for s in sys.argv[1:]:
        report(s.strip("/"))
