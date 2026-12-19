# ai-novels

AIとの対話で生成し、人が編集した小説の置き場です。

公開ページ: https://iepyon.github.io/ai-novels/

> [!NOTE]
> **ご注意**
> - ここにある小説は、生成AI（Claude、Geminiなど）が書いた文章をもとに、人が選んで編集したものです。
> - 物語はフィクションです。実在の人物・作品・出来事が出てきますが、描かれた内容は創作で、事実とは限りません。
> - 作品に付けた解説は事実を確かめて書いていますが、誤りが残っている可能性があります。ただし「おまかせください」の解説は、作中世界の文書という体裁で書いた架空のものです。

## 作品

| タイトル | 概要 | 読む |
| --- | --- | --- |
| ドン・キホーテ・デ・ラ・プロンプタ | AIの出力に天啓を見た定年退職エンジニアが、AI従士サンチョと「点と点を繋ぎすぎる」冒険に出る。全八章。 | [ページを開く](https://iepyon.github.io/ai-novels/don-quixote-de-la-prompta/) |
| ときめきの懐疑 | 1637年冬、片づけの本に従ってデカルトがすべてを捨てはじめる短編。史実を確かめた解説つき。初出は [note](https://note.com/iepyon/n/n71a04e9c3968)。 | [ページを開く](https://iepyon.github.io/ai-novels/tokimeki-no-kaigi/) |
| おまかせください | 決断に疲れたエヌ氏がAIに人生を委ね、八年かけてすべてを最適化されていくSF短編。作者のポッドキャスト「Silicon Biotope」番外編1で発表したショートショートを描き直したもの。未来の当局が「これは悲劇ではない」と読み直す、架空の解説つき。初出は [Spotify](https://open.spotify.com/episode/6urOSkwXJilWV7E0CKZFs3)。 | [ページを開く](https://iepyon.github.io/ai-novels/omakase-kudasai/) |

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
└── tokimeki-no-kaigi/
    ├── index.html                  本編と解説
    ├── og.png
    └── img/*.svg                   差し絵（3枚）
└── omakase-kudasai/
    ├── index.html                  本編と架空の解説
    └── og.png
```

新しい作品は、フォルダを1つ足して `index.html` を置き、トップの `index.html` と この README の一覧に1行足せば公開できます。

## 制作について

- 本文はAIとの対話で生成し、人が構成・推敲・編集しました。
- 差し絵はSVGで描いたオリジナルです。
- 「ときめきの懐疑」の解説は、Google Gemini が生成した文章をもとに、Claude が事実を確認して書き直したものです。
- 登場する人物・団体・製品はすべて架空です。

## ライセンス

本文は [クリエイティブ・コモンズ 表示 4.0 国際（CC BY 4.0）](https://creativecommons.org/licenses/by/4.0/deed.ja) で公開しています。詳しくは [LICENSE](LICENSE) を参照してください。
