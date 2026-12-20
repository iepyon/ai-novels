# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A shelf of Japanese short novels written with AI and edited by a human, published as a static GitHub Pages site at https://iepyon.github.io/ai-novels/. There is no build step, package manager, linter or test suite: every page is hand-written HTML with inline `<style>` (and occasionally a small inline `<script>`), served as-is from the default branch. Text is licensed CC BY 4.0 (`LICENSE`).

To preview, serve the repo root (e.g. `python3 -m http.server`) and open `/` or `/<work>/`. Pages load Google Fonts, so they render with fallback fonts offline. For a render check, use the pre-installed Playwright/Chromium to screenshot a page.

## Structure

- `index.html` — the top page (bookshelf). One `.feature` card for the newest work, then `ul.works` cards for the rest, numbered `No.00N`, each using the work's `og.png` as its cover, with a logline and `.tags` (genre, length, extras, `YYYY.MM`). The header has a `N STORIES ／ 最終更新 YYYY.MM` line.
- `<work-slug>/` — one folder per work (romanized Japanese slug):
  - `index.html` — the complete work (body text, and for some works a commentary/背景資料 section, often a collapsible appendix). Each page is self-contained with its own design, fonts and color scheme; there is no shared CSS. Each has full OGP/Twitter meta tags pointing at `https://iepyon.github.io/ai-novels/<slug>/og.png` and a `<footer>` with credits, the CC BY 4.0 link and `← 作品一覧へ戻る`.
  - `og.png` — 1200×630 share image, also used as the cover card on the top page. There is no generator script in the repo.
  - `img/*.svg` — original SVG illustrations (some animated). Most works reference them with `<img src="img/...">`; `akaten-no-koma` instead inlines its SVGs directly in `index.html` and keeps `img/` only as source material.
- `README.md` — mirrors the top page: a table of works, a directory tree, and production notes (which AI wrote what, who fact-checked commentaries).

## Adding or changing a work

Adding a work means: a new folder with `index.html` (+ `og.png`, `img/`), then updating **both** the top `index.html` (move the previous feature into the `ul.works` grid, add the new feature, bump the story count and 最終更新 date) **and** the README table, tree and 制作について notes. Keep those three in sync whenever a title, logline or tag changes.

Conventions visible in the history:
- The standard fiction disclaimer (「この物語はフィクションです。」…) lives on the top page and README only; per-work footers no longer repeat it.
- Characters, organizations, products and (in recent works) countries are fictional; commentary/appendix sections are fact-checked against primary sources and should only claim what those sources state.
- Commit messages are prefixed with the work's slug or title (e.g. `akaten-no-koma: ...`, `AI信教狂騒曲: ...`) or `Top page` / `README` for site-level changes.
