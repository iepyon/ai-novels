---
name: finish-and-pr
description: 作品やトップページへの変更を仕上げて、チェック・表示確認・コミット・プッシュ・PR作成まで行う。「仕上げて」「確認して」「PRにして」「公開できる状態にして」と言われたとき、また作業の区切りでコミットするときに使う。
---

# 仕上げとPR

## 1. 機械チェック

```
python3 scripts/check_site.py            # 全体
python3 scripts/check_site.py <slug>     # 1作品＋トップ/READMEとの同期
```

エラーは直す。警告は理由があれば残してよいが、報告する。

見ているもの：HTMLのタグの閉じ忘れ、id の重複、ページ内リンクの飛び先、OGP一式と URL、og.png が 1200×630 か、画像の参照切れと alt、footer の CC BY 4.0 と戻りリンク、footer にフィクションの但し書きを重複させていないか、動きに prefers-reduced-motion があるか、トップのカードと作品フォルダの対応・No. の連番・`N STORIES`・トップの og:image、README の作品表とツリー。

## 2. 表示確認（必ず目で見る）

```
node scripts/shoot.mjs <slug> /          # PC 1280px とスマホ 390px。長いページは数か所を抜き出す
node scripts/shoot.mjs <slug> --dark     # ダークモード
node scripts/shoot.mjs <slug> --reduced  # 動きを止めた状態
node scripts/shoot.mjs <slug> --full     # ページ全体を1枚で
```

画像は `.shots/`（git 管理外）に出る。Read で開いて、文字の詰まり、吹き出しや図の崩れ、スマホ幅での横はみ出し、挿絵の位置を確かめる。スクリプトはコンソールエラー・読み込み失敗・横はみ出しも報告する。ユーザーに見せる画像は `--scale=2` で撮る。

手で見たいときは `node scripts/serve.mjs 8000`（または `python3 -m http.server`）。

## 3. コミット

- 1つの変更 = 1コミット。メッセージの先頭に対象をつける：`<slug>: …`（例：`akaten-no-koma: add dry retorts to Koma in part 1`）、`Top page: …`、`README: …`。
- 内容が多いときは本文に箇条書きで書く（何を、なぜ）。
- 作品のタイトル・あらすじ・タグを変えたら、トップと README も同じコミットか直後のコミットでそろえる。

## 4. プッシュとPR

- 指定された作業ブランチにプッシュする。PRはユーザーに頼まれたときだけ作る。
- PRは日本語。これまでの型：

  ```
  ## 概要
  新作「◯◯」（No.00N）を追加します。（初出・下敷きにしたもの）

  ## 内容
  - `<slug>/index.html`：本編（と解説）。見せ方の工夫
  - `<slug>/img/*.svg`：挿絵 N 枚（動く／動きを減らす設定で静止）
  - `<slug>/og.png`：SNS共有用の画像
  - `index.html`、`README.md`：作品一覧に追加

  ## 書き直し・レビューのポイント（あれば）
  ## ファクトチェック（解説・付録があれば）

  PC幅・スマホ幅で表示を確認済み。
  ```
