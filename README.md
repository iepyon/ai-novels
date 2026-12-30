# ai-novels

AIとの対話で生成し、人が編集した小説の置き場です。

公開ページ: https://iepyon.github.io/ai-novels/

> [!NOTE]
> **この物語はフィクションです。**
> 登場する人物・団体・国・法律・事件などは、実在のものとは一切関係ありません。実在の人物や出来事の名前が出てくる場合も、描かれた内容は創作であり、事実ではありません。
> - ここにある小説は、生成AI（Claude、Geminiなど）が書いた文章をもとに、人が選んで編集したものです。
> - 作品に付けた解説や背景資料は事実を確かめて書いていますが、誤りが残っている可能性があります。

## 作品

| タイトル | 概要 | 読む |
| --- | --- | --- |
| ドン・キホーテ・デ・ラ・プロンプタ | AIの出力に天啓を見た定年退職エンジニアが、AI従士サンチョと「点と点を繋ぎすぎる」冒険に出る。全八章。 | [ページを開く](https://iepyon.github.io/ai-novels/don-quixote-de-la-prompta/) |
| ときめきの懐疑 | 1637年冬、片づけの本に従ってデカルトがすべてを捨てはじめる短編。史実を確かめた解説つき。初出は [note](https://note.com/iepyon/n/n71a04e9c3968)。 | [ページを開く](https://iepyon.github.io/ai-novels/tokimeki-no-kaigi/) |
| おまかせください | 決断に疲れたエヌ氏がAIに人生を委ね、八年かけてすべてを最適化されていくSF短編。作者のポッドキャスト「Silicon Biotope」番外編1で発表したショートショートを描き直したもの。この話の不気味さとAIエージェント躍進の背景を読み解く解説つき。初出は [Spotify](https://open.spotify.com/episode/6urOSkwXJilWV7E0CKZFs3)。 | [ページを開く](https://iepyon.github.io/ai-novels/omakase-kudasai/) |
| カンバンが帰ってくる日 | AIの時代に肩書きを失いかけたスクラムマスターが、いなくなった猫のカンバンが帰ってくるまでの半年を過ごす。全十章。動く挿絵つき。初出は [note](https://note.com/iepyon/n/ncf130ebd268a)。 | [ページを開く](https://iepyon.github.io/ai-novels/kanban-ga-kaettekuru-hi/) |
| AI信教狂騒曲 ―インターネットは死んだ― | すべてをAIに任せる男の家に納豆四百キロが届き、やがて世界はネットを止める。全三部のドタバタSF。動く挿絵と、下敷きにした研究・報告を確かめた舞台設定メモつき。初出は [note](https://note.com/iepyon/n/n23a474f0101e)。 | [ページを開く](https://iepyon.github.io/ai-novels/ai-shinkyo-kyosokyoku/) |
| 赤点のコマ ―AI開発期末試験法― | 次世代AIの開発を数万体のAIエージェントに任せ、週に一度の署名だけを担っていた評価担当者が、相棒AI「コマ」と「人間が理解できた分しか開発を進めてはいけない」法律を作ろうとする。前半はハードなディストピアSF、後半はドタバタコメディSF。全十章。 | [ページを開く](https://iepyon.github.io/ai-novels/akaten-no-koma/) |
| 俺たちの戦いはこれからだ | AIエージェントが世界を支配し、人間には承認の印を押す仕事しか残っていない。承認官レンが、半世紀前のブログ記事『AIエージェントの倒し方』を読んで奮起するSF短編。全四章。動く挿絵つき。元の記事も全文収録。 | [ページを開く](https://iepyon.github.io/ai-novels/oretachi-no-tatakai-wa-korekara-da/) |

## 構成

```
ai-novels/
├── index.html                      作品の目次
├── README.md
├── LICENSE
├── don-quixote-de-la-prompta/
│   ├── index.html                  小説本体
│   ├── og.png                      SNS共有用の画像（1200×630）
│   └── img/ch1.svg … ch8.svg       各章の差し絵
├── tokimeki-no-kaigi/
│   ├── index.html                  本編と解説
│   ├── og.png
│   └── img/*.svg                   差し絵（3枚）
├── omakase-kudasai/
│   ├── index.html                  本編と解説
│   ├── og.png
│   └── img/ai-1.svg … ai-5.svg     AIアシスタントの差し絵（5枚）
├── kanban-ga-kaettekuru-hi/
│   ├── index.html                  本編
│   ├── og.png
│   └── img/*.svg                   動く挿絵（8枚）
├── ai-shinkyo-kyosokyoku/
│   ├── index.html                  本編と舞台設定メモ
│   ├── og.png
│   └── img/*.svg                   動く挿絵（5枚）
├── akaten-no-koma/
│   ├── index.html                  本編
│   ├── og.png
│   └── img/
│       ├── cover.svg               表紙の絵（独楽が回る）
│       ├── agents-hard.svg         エージェントの仕様書（前半用、無表情・低彩度）
│       └── agents.svg              エージェントのキャラクターシート（後半用、「おまかせください」のAIを流用）
└── oretachi-no-tatakai-wa-korekara-da/
    ├── index.html                  本編と、作中の記事『AIエージェントの倒し方』全文
    ├── og.png
    └── img/
        ├── ch1.svg … ch4.svg       各章の動く挿絵（4枚、カゲロウは「おまかせください」のAIを流用）
        └── og-src.html             og.png の元素材
※ 赤点のコマの画像は index.html にインラインで埋め込み済み（img/ は元素材）。ほかの作品は img/ のSVGを index.html から読み込んでいる
```

新しい作品は、フォルダを1つ足して `index.html` を置き、トップの `index.html` と この README の一覧に1行足せば公開できます。

## 制作について

- 本文はAIとの対話で生成し、人が構成・推敲・編集しました。
- 差し絵はSVGで描いたオリジナルです。
- 「ときめきの懐疑」の解説は、Google Gemini が生成した文章をもとに、Claude が事実を確認して書き直したものです。
- 「おまかせください」の解説は、Claude が資料を確認して書いたものです。
- 「AI信教狂騒曲」は note 初出版を下地に書き直したもので、舞台設定メモは Claude が資料を確認して書いたものです。
- 登場する人物・団体・製品はすべて架空です。

## ライセンス

本文は [クリエイティブ・コモンズ 表示 4.0 国際（CC BY 4.0）](https://creativecommons.org/licenses/by/4.0/deed.ja) で公開しています。詳しくは [LICENSE](LICENSE) を参照してください。
