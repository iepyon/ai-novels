---
name: illustrate
description: 作品の挿絵・概念図・キャラクターシート・表紙・SNS共有用の og.png を SVG で描く。「挿絵をつけて」「図を入れて」「動く挿絵」「キャラクターシート」「OG画像を作って」「表紙を描き直して」と言われたときに使う。
---

# 挿絵・図版・OG画像

挿絵はすべて**SVGで描いたオリジナル**（README の「制作について」に明記）。既存の作品のキャラクターや有名作品の絵柄を写さない。

## 種類と置き方

- **挿絵**（各章・各場面に1枚）：`<slug>/img/<name>.svg` に置き、`<figure><img src="img/<name>.svg" alt="…"></figure>` で参照する。章ごとの命名は `ch1.svg`…。
- **概念図**（設計資料風の図、`fig.N`）：本文に**インラインSVG**で書く。`<figure class="diag" aria-labelledby="fcN">` ＋ `<figcaption id="fcN">`。
- **表紙・キャラクターシート**：インラインにする場合は `img/` に元素材を残す。インラインにしたら**元素材と本文の中身がずれないよう**、設定を変えたときは両方直す。
- インラインSVGでは、`id` と `@keyframes` の名前に接頭辞（例：`cv-`、`ag-`）をつけ、ページ側や他のSVGと衝突させない（`check_site.py` が重複 id を検出する）。
- インラインSVGには `aria-label`（または `aria-labelledby`）で絵の内容を文章で書く。`<img>` には `alt`。装飾だけなら `aria-hidden="true"` / `alt=""`。

## 絵の方針

- ページの配色に合わせる。前後半で雰囲気が反転する作品では絵も反転させる（「赤点」：前半は無表情・低彩度の仕様書 `agents-hard.svg`、後半はかわいい版 `agents.svg`）。
- キャラクターの流用は作品間でのみ行い、そのことを記録する（「赤点」のエージェントは「おまかせください」のAIデザインを流用）。
- 文字を入れる場合、本文の最新の表記（人名のカタカナ表記など）にそろえる。
- 場面によっては**挿絵を入れない**ほうがよい（「ときめき」では暗くなっていく区間から挿絵を外した）。

## 動く挿絵

- CSSアニメーション（SVG内の `<style>` に `@keyframes`）で動かす。ループは控えめに。
- 必ず止める指定を入れる：`@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }`
- 本文の文に合わせて動く演出（「おまかせ」の、読むとカーテンが閉じる）は IntersectionObserver で。音を伴うなら既定オフ（`new-work` スキル参照）。

## og.png（1200×630）

- SNSのリンク表示と、トップページのカード表紙を兼ねる。作品名と、作品を一目で伝える絵を入れる。カードでは小さく表示されるので、文字は大きく。
- 作り方：1200×630 の SVG か HTML を作り、
  ```
  node scripts/make_og.mjs <slug>/img/og-src.svg <slug>/og.png        # アニメーションは --at=秒 の時点で止める
  ```
  元素材の SVG/HTML は `img/` に残してよい。
- 作ったら必ず画像を開いて目で確かめる（文字の欠け、はみ出し、日本語フォントの読み込み）。1MB を超えないようにする。
- キャラクターや設定を変えたら og.png も作り直す（「赤点」：`remake og with new characters`）。

## 確認

`node scripts/shoot.mjs <slug>` と `node scripts/shoot.mjs <slug> --reduced` で、PC幅・スマホ幅、動きを止めた状態を撮って確認する。
