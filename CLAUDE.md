# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A shelf of Japanese short novels written with AI and edited by a human, published as a static GitHub Pages site at https://iepyon.github.io/ai-novels/. There is no build step or package manager: every page is hand-written HTML with inline `<style>` (and occasionally a small inline `<script>`), served as-is from the default branch. Text is licensed CC BY 4.0 (`LICENSE`). The user works in Japanese; write prose, PRs and skill docs in Japanese.

## 裏テーマ

この本棚全体の裏テーマは、小説を通じて描かれる、第一読者である iepyon 自身の「AI時代の喪失と再生の物語」である。個々の作品はそれぞれ独立したフィクションだが、新作を書くとき・推敲するとき・並びや解説を考えるときは、この底流を意識すること。あくまで「裏」のテーマなので、作品本文やトップページ・README で明示的に語ることはせず、本人から頼まれた場合に限って表に出す。

## Commands

```
python3 scripts/check_site.py [<slug>]     # lint: HTML nesting, duplicate ids, OGP, og.png size, alt, footer, top page / README sync
node scripts/shoot.mjs <slug> / [--full] [--dark] [--reduced] [--scale=2]
                                           # screenshots at PC 1280px and phone 390px into .shots/ (gitignored); reports console errors, 404s, horizontal overflow
node scripts/make_og.mjs <src.svg|src.html> <slug>/og.png [--at=SECONDS]   # render a 1200×630 OG image
node scripts/serve.mjs 8000                # local preview server
python3 scripts/stats.py <slug> [...]      # body character count per chapter (+ dialogue ratio, appendix count) for compress/expand work
```

The scripts need no install: Playwright is global, so `shoot.mjs` / `make_og.mjs` load it via `createRequire`. Run `check_site.py` before every commit and look at the screenshots (Read the PNGs) after any visual change.

## Harness (`.claude/`)

Skills reflect the recurring workflows from past sessions: `write-draft` (write, rewrite or compress the prose itself: design memo → chapters → length), `new-work` (put a work on the site: folder, page, og.png, top page + README), `review-passes` (one review lens per pass, one commit per pass), `fact-check` (commentary/appendix claims against primary sources), `illustrate` (SVG illustrations, inline diagrams, animated art, og.png), `finish-and-pr` (checks, screenshots, commit/PR format). Subagents: `story-reviewer` (independent read on one lens, reports only) and `fact-checker` (verifies claims, reports only).

## Structure

- `index.html` — the top page (bookshelf). One `.feature` card for the newest work, then `ul.works` cards for the rest, numbered `No.00N`, each using the work's `og.png` as its cover, with a logline and `.tags` (genre, length, extras, `YYYY.MM`). The header has a `N STORIES ／ 最終更新 YYYY.MM` line.
- `<work-slug>/` — one folder per work (romanized Japanese slug):
  - `index.html` — the complete work (body text, and for some works a commentary/背景資料 section, often a collapsible appendix). Each page is self-contained with its own design, fonts and color scheme; there is no shared CSS. Each has full OGP/Twitter meta tags pointing at `https://iepyon.github.io/ai-novels/<slug>/og.png` and a `<footer>` with credits, the CC BY 4.0 link and `← 作品一覧へ戻る`.
  - `og.png` — 1200×630 share image, also used as the cover card on the top page. Generate with `scripts/make_og.mjs`; earlier images have no source kept.
  - `img/*.svg` — original SVG illustrations (some animated). Most works reference them with `<img src="img/...">`; `akaten-no-koma` instead inlines its SVGs directly in `index.html` and keeps `img/` only as source material.
- `README.md` — mirrors the top page: a table of works, a directory tree, and production notes (which AI wrote what, who fact-checked commentaries).
- `scripts/` — the check/screenshot/OG tools above; `.claude/` — skills, subagents, permissions.

## Adding or changing a work

Adding a work (see the `new-work` skill) means: a new folder with `index.html` (+ `og.png`, `img/`), then updating **both** the top `index.html` (move the previous feature into the `ul.works` grid, add the new feature, bump the story count and 最終更新 date) **and** the README table, tree and 制作について notes. Keep those three in sync whenever a title, logline or tag changes; `check_site.py` catches most drift.

Conventions visible in the history:
- The standard fiction disclaimer (「この物語はフィクションです。」…) lives on the top page and README only; per-work footers no longer repeat it.
- Characters, organizations, products and (in recent works) countries are fictional; commentary/appendix sections are fact-checked against primary sources and should only claim what those sources state.
- Commit messages are prefixed with the work's slug or title (e.g. `akaten-no-koma: ...`, `AI信教狂騒曲: ...`) or `Top page` / `README` for site-level changes.
