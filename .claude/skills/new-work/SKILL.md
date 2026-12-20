---
name: new-work
description: 新しい小説をこのサイトに1作追加する。note・ポッドキャスト・Geminiなどの原稿を渡されて「Web小説にして」「新作を追加して」と言われたとき、またはゼロから新作を書いて載せるときに使う。作品フォルダの作成、ページのデザイン、トップページとREADMEの更新までを扱う。
---

# 新作を追加する

これまでの6作（No.001〜006）は、すべてこの手順で作られている。1作 = 1フォルダ = 1ページ。ビルドはない。

## 0. まず確かめること（迷ったら聞く）

- **原稿の扱い**：既発表の原文をそのまま載せるのか（「カンバン」：原文どおり、全角「？」への統一1か所のみ）、描き直すのか（「おまかせください」「AI信教狂騒曲」）、新しく書くのか（「赤点のコマ」）。原文どおりの場合、勝手に推敲しない。
- **初出**：note / Spotify などの URL。README の概要に「初出は [note](...)」と書く。
- **解説・背景資料をつけるか**：つける場合は `fact-check` スキルを使う。
- **ライセンス**：本文は CC BY 4.0。他人の原作を描き直す場合は、原作者の了承を確認する（PR #1 では「原作者本人の確認済み」と書いた）。

## 1. スラッグとフォルダ

- フォルダ名は日本語タイトルのローマ字（ヘボン式、小文字、ハイフン区切り）。例：`akaten-no-koma`、`kanban-ga-kaettekuru-hi`。
- 置くもの：`index.html`、`og.png`（1200×630）、`img/*.svg`（挿絵の元素材）。

## 2. ページ（`<slug>/index.html`）

各作品は**独立したデザイン**を持つ。共通CSSはないので、既存の作品を1つ開いて骨組みだけ借り、配色・書体・見せ方は作品ごとに考える（例：「ときめき」は捨てるほど背景が暗くなり夜明けで終わる、「おまかせ」は読み進めるほど色が抜けAIの吹き出しだけ色が残る、「カンバン」は付箋とホワイトボード、「赤点」は前半が夜の計算機・後半が答案用紙と赤ペン）。

必須の骨組み（`scripts/check_site.py` が確かめる）：

- `<html lang="ja">`、viewport、`<title>`、`description`
- OGP 一式：`og:type=article`、`og:title`、`og:description`、`og:url=https://iepyon.github.io/ai-novels/<slug>/`、`og:image=…/<slug>/og.png`、`og:image:width=1200`、`og:image:height=630`、`og:site_name=ai-novels`、`og:locale=ja_JP`、`twitter:card=summary_large_image`
- 冒頭に `← 作品一覧へ` へのリンク（`href="../"`）
- `<footer>`：制作の説明（「本編はAIとの対話で生成し、人が編集したものです」「挿絵はSVGで描いたオリジナルです」など）、CC BY 4.0 へのリンク、`← 作品一覧へ戻る`（`href="../"`）。
- **フィクションの但し書きは作品ページに書かない**（トップと README にだけ置く方針。コミット 8c78ec7）。

よく使う作り：

- 書体は Google Fonts（Dela Gothic One、Zen Old Mincho、Zen Kaku Gothic New、DotGothic16、M PLUS 1 Code など）。本文は `p { text-indent: 1em }`、会話は `p.talk { text-indent: 0 }`。
- `color-scheme: light dark` と `light-dark()` で両モード対応。
- 章は `<h2 id="hN"><span class="no">0N</span>章題</h2>`、目次は `<nav class="toc">`。
- AIの台詞は名札つきの吹き出し：`<p class="talk koma">` と `p.talk.koma::before { content: "◉ KOMA ／ AI"; }`（`akaten-no-koma` 参照）。
- 解説・付録は `<details>` で**既定は閉じる**。本文から「解説を読む」で `#commentary` に飛んだときだけ開く小さなスクリプトを置く（`tokimeki-no-kaigi` / `omakase-kudasai` の末尾の `<script>` をそのまま使える）。
- 動きは必ず `@media (prefers-reduced-motion: reduce)` で止める。
- 音は既定オフ。「音を出す」トグルでオンにしたときだけ、Web Audio で合成して鳴らす（音声ファイルは置かない。`omakase-kudasai` 参照）。
- 挿絵の扱いは `illustrate` スキル。

## 3. 作中の設定（これまでの方針）

- 人物・団体・製品・国は**架空**にする。実在の国を舞台にしない方がよい場面では架空の国にする（「赤点」：アズマ共和国、ガルニア合衆国）。実在の政治家を思わせる人物も架空にする。
- 現実の出来事を下敷きにした場合は、footer に「〜をゆるく下敷きにしています」と書く。
- 作者の実名は本文・解説に出さない。

## 4. トップページと README を同期する

3か所をそろえる。`python3 scripts/check_site.py` がずれを検出する。

1. **`index.html`（トップ）**
   - 新作を `<a class="feature">`（最新作）にする。それまでの最新作は `ul.works` の先頭の `<li>` に移す。
   - `No.00N` を連番でふる。カードの中身：`.title`、`.logline`（1〜2文。説明ではなく引きのある一文）、`.tags`（`<span class="g">ジャンル</span>`、長さ「全十章」「短編」、付録の有無「解説つき」「動く挿絵」、`YYYY.MM`）。
   - ヘッダーの `N STORIES ／ 最終更新 YYYY.MM` を更新する。
   - `<meta property="og:image">` を新作の `og.png` に差し替える。
   - 必要なら `.lead2` のキャッチコピーに新作を織り込む。
2. **`README.md`**：作品表に1行（タイトル｜概要｜`[ページを開く](https://iepyon.github.io/ai-novels/<slug>/)`）、「構成」のツリー、「制作について」（どのAIが何を書き、誰が事実確認したか）。
3. **作品ページ**のタイトル・説明文とカードの題名が食い違っていないか。

## 5. 仕上げ

`finish-and-pr` スキルの手順で、チェック → PC/スマホ幅の表示確認 → コミット → PR。
大きく書いた新作は、PRの前に `review-passes` スキルで推敲レビューを回す。
