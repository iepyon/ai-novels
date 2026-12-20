#!/usr/bin/env python3
"""サイト全体の整合性チェック。依存なし。

  python3 scripts/check_site.py          # すべての作品
  python3 scripts/check_site.py <slug>   # 1作品だけ（トップ/READMEとの同期も見る）

エラーがあれば終了コード 1。警告は終了コードに影響しない。
"""
import re
import struct
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://iepyon.github.io/ai-novels/"
DISCLAIMER = "この物語はフィクションです"

errors, warnings = [], []


def err(where, msg):
    errors.append(f"ERROR {where}: {msg}")


def warn(where, msg):
    warnings.append(f"warn  {where}: {msg}")


class Collector(HTMLParser):
    """タグの入れ子・ID・メタ・リンク・画像を集める。"""

    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
            "meta", "param", "source", "track", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.ids, self.meta, self.links, self.imgs = [], {}, {}, [], []
        self.problems = []
        self.in_footer = 0
        self.footer_text = []
        self.title = None
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in self.VOID:
            self.stack.append((tag, self.getpos()[0]))
        if "id" in a:
            self.ids.setdefault(a["id"], []).append(self.getpos()[0])
        if tag == "meta":
            key = a.get("property") or a.get("name")
            if key:
                self.meta[key] = a.get("content", "")
        if tag == "a" and "href" in a:
            self.links.append((a["href"], self.getpos()[0]))
        if tag == "img":
            self.imgs.append((a.get("src", ""), a.get("alt"), self.getpos()[0]))
        if tag == "footer":
            self.in_footer += 1
        if tag == "title":
            self._in_title = True

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.setdefault(a["id"], []).append(self.getpos()[0])
        if tag == "img":
            self.imgs.append((a.get("src", ""), a.get("alt"), self.getpos()[0]))
        if tag == "meta":
            key = a.get("property") or a.get("name")
            if key:
                self.meta[key] = a.get("content", "")

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if tag == "footer":
            self.in_footer -= 1
        if tag == "title":
            self._in_title = False
        # 直近の同名タグまで巻き戻す（<p> の省略閉じなどを許容）
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for t, line in self.stack[i + 1:]:
                    if t not in {"p", "li", "dt", "dd", "tr", "td", "th", "option"}:
                        self.problems.append(f"<{t}> (line {line}) が </{tag}> の前に閉じられていない")
                del self.stack[i:]
                return
        self.problems.append(f"対応する開始タグがない </{tag}> (line {self.getpos()[0]})")

    def handle_data(self, data):
        if self.in_footer:
            self.footer_text.append(data)
        if self._in_title:
            self.title = (self.title or "") + data


def parse(path):
    c = Collector()
    c.feed(path.read_text(encoding="utf-8"))
    c.close()
    return c


def png_size(path):
    b = path.read_bytes()[:24]
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", b[16:24])


def work_dirs():
    return sorted(p.parent for p in ROOT.glob("*/index.html"))


def check_html_basics(where, c):
    for p in c.problems[:10]:
        err(where, p)
    for i, lines in c.ids.items():
        if len(lines) > 1:
            err(where, f'id="{i}" が重複 (lines {lines[:5]})  ※インラインSVGは id に接頭辞をつける')
    for href, line in c.links:
        if href.startswith("#") and len(href) > 1 and href[1:] not in c.ids:
            err(where, f"ページ内リンク {href} の飛び先がない (line {line})")


def check_work(d):
    slug = d.name
    where = f"{slug}/index.html"
    html = (d / "index.html").read_text(encoding="utf-8")
    c = parse(d / "index.html")
    check_html_basics(where, c)

    if 'lang="ja"' not in html[:200]:
        err(where, '<html lang="ja"> がない')
    if 'name="viewport"' not in html:
        err(where, "viewport メタがない")
    if not c.title:
        err(where, "<title> がない")
    for k in ["description", "og:title", "og:description", "og:url", "og:image",
              "og:image:width", "og:image:height", "twitter:card"]:
        if k not in c.meta:
            err(where, f"meta {k} がない")
    if c.meta.get("og:url") and c.meta["og:url"] != f"{BASE}{slug}/":
        err(where, f"og:url が {BASE}{slug}/ でない: {c.meta['og:url']}")
    if c.meta.get("og:image") and c.meta["og:image"] != f"{BASE}{slug}/og.png":
        err(where, f"og:image が {BASE}{slug}/og.png でない")
    if c.meta.get("og:type") != "article":
        warn(where, 'og:type が "article" でない')

    og = d / "og.png"
    if not og.exists():
        err(slug, "og.png がない")
    else:
        size = png_size(og)
        if size != (1200, 630):
            err(slug, f"og.png が 1200×630 でない: {size}")
        if og.stat().st_size > 1_000_000:
            warn(slug, f"og.png が大きい ({og.stat().st_size // 1024} KB)")

    for src, alt, line in c.imgs:
        if not src.startswith(("http", "data:")) and not (d / src).exists():
            err(where, f"画像が見つからない: {src} (line {line})")
        if alt is None:
            err(where, f"alt がない img: {src} (line {line})")
    # インラインSVGの説明
    for m in re.finditer(r"<svg\b([^>]*)>", html):
        attrs = m.group(1)
        if 'aria-hidden="true"' in attrs:
            continue
        if not re.search(r'aria-label=|aria-labelledby=|role="img"', attrs):
            line = html.count("\n", 0, m.start()) + 1
            warn(where, f"インラインSVGに aria-label / aria-labelledby がない (line {line})")

    footer = "".join(c.footer_text)
    if not footer:
        err(where, "<footer> がない")
    else:
        if "CC BY 4.0" not in footer and "表示 4.0" not in footer:
            err(where, "footer に CC BY 4.0 の表記がない")
        if 'href="../"' not in html:
            err(where, '作品一覧へ戻るリンク (href="../") がない')
        if DISCLAIMER in footer:
            warn(where, "footer にフィクションの但し書きがある（トップと README だけに置く方針）")

    if re.search(r"animation|@keyframes|<animate", html) and "prefers-reduced-motion" not in html:
        warn(where, "アニメーションがあるのに prefers-reduced-motion の指定がない")
    for svg in sorted((d / "img").glob("*.svg")) if (d / "img").exists() else []:
        s = svg.read_text(encoding="utf-8")
        if re.search(r"@keyframes|<animate", s) and "prefers-reduced-motion" not in s:
            warn(f"{slug}/img/{svg.name}", "動くSVGに prefers-reduced-motion の指定がない")

    return c


def check_index(works):
    where = "index.html"
    path = ROOT / "index.html"
    html = path.read_text(encoding="utf-8")
    c = parse(path)
    check_html_basics(where, c)

    cards = re.findall(r'<a class="feature" href="([^"/]+)/"', html) + \
        re.findall(r'<a href="([^"/]+)/">\s*<img src="\1/og\.png"', html)
    slugs = [w.name for w in works]
    for s in slugs:
        if s not in cards:
            err(where, f"{s} のカードがない")
    for s in cards:
        if s not in slugs:
            err(where, f"存在しない作品 {s} へのカード")
    if len(cards) != len(set(cards)):
        err(where, "同じ作品のカードが重複")

    m = re.search(r"(\d+) STORIES", html)
    if not m or int(m.group(1)) != len(slugs):
        err(where, f"「N STORIES」の数が作品数 {len(slugs)} と合わない")
    nos = re.findall(r'<span class="no">No\.(\d+)</span>', html)
    if sorted(int(n) for n in nos) != list(range(1, len(slugs) + 1)):
        err(where, f"No. の連番が崩れている: {nos}")

    feature = re.search(r'<a class="feature" href="([^"/]+)/"', html)
    if feature and c.meta.get("og:image") != f"{BASE}{feature.group(1)}/og.png":
        warn(where, "トップの og:image が最新作（feature）の og.png になっていない")
    if DISCLAIMER not in html:
        err(where, "フィクションの但し書きがない")

    # カードのタイトルと各作品の <title> の一致
    for s in slugs:
        t = (ROOT / s / "index.html").read_text(encoding="utf-8")
        mt = re.search(r"<title>(.*?)</title>", t, re.S)
        block = re.search(rf'href="{re.escape(s)}/".*?<span class="title">(.*?)</span>', html, re.S)
        if mt and block:
            title = mt.group(1).strip()
            if block.group(1).strip() not in title:
                warn(where, f"{s} のカードの題名「{block.group(1).strip()}」が <title>「{title}」と違う")


def check_readme(works):
    where = "README.md"
    md = (ROOT / "README.md").read_text(encoding="utf-8")
    for w in works:
        if f"{BASE}{w.name}/" not in md:
            err(where, f"作品表に {w.name} の行（{BASE}{w.name}/）がない")
        if f"{w.name}/" not in md.split("## 構成", 1)[-1]:
            warn(where, f"「構成」のツリーに {w.name}/ がない")
    if DISCLAIMER not in md:
        err(where, "フィクションの但し書きがない")


def main():
    works = work_dirs()
    only = sys.argv[1:] or None
    if only:
        unknown = [s for s in only if not (ROOT / s / "index.html").exists()]
        if unknown:
            sys.exit(f"作品フォルダが見つからない: {unknown}")
    for d in works:
        if not only or d.name in only:
            check_work(d)
    check_index(works)
    check_readme(works)

    for line in warnings + errors:
        print(line)
    print(f"\n{len(works)} works checked: {len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
