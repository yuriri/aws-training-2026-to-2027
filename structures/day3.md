# Day3 構成図：Serverless Framework + AppSync + Lambda

## 何を作るのか

**Day2の翻訳APIを、GraphQLで呼べる形**に作り直す。
CloudFormationを直接書く代わりに、Serverless Frameworkの `serverless.yml` に短く書く。

| | Day2 | Day3 |
|---|---|---|
| 書くもの | CloudFormationテンプレート | `serverless.yml` |
| APIの受付 | API Gateway | AppSync |
| 呼び方 | URL（`GET /hello?text=...`） | GraphQL（`translate(text: "...")`） |
| 処理 | Lambda → Amazon Translate | 同じ |

## 構成図

```mermaid
flowchart LR
    User["AppSyncのクエリ画面 / curl"]

    subgraph Stack["CloudFormationスタック：yusa-handson-day3-dev"]
        subgraph AppSync["AppSync（GraphQL API）"]
            Schema["スキーマ<br/>何を呼べるか"]
            Resolver["リゾルバ<br/>どこにつなぐか"]
            DS["データソース<br/>つなぎ先のLambda"]
        end
        DSRole{{"AppSync用のロール<br/>AppSyncがLambdaを呼ぶ許可"}}
        Lambda["Lambda（Python）<br/>処理の本体"]
        Role{{"実行ロール<br/>Lambdaが他のサービスを使う許可"}}
    end

    Translate["Amazon Translate<br/>翻訳"]

    User -->|"1. クエリ + APIキー"| Schema
    Schema -->|"2"| Resolver
    Resolver -->|"3"| DS
    DS -->|"4. 呼び出す"| Lambda
    Lambda -->|"5. 翻訳を頼む"| Translate

    DSRole -.->|"4を許可"| DS
    Role -.->|"5を許可"| Lambda
```

- 実線：リクエストの流れ（翻訳結果は、同じ道を逆にたどって返る）
- 点線：許可

## serverless.yml からデプロイまで

```mermaid
flowchart LR
    A["serverless.yml<br/>自分で書く"] -->|"serverless deploy"| B["CloudFormationテンプレート<br/>自動で作られる"]
    B --> C["スタック<br/>AWSのリソース一式"]
```

最後はDay1、Day2と同じく、CloudFormationのスタックになる。

## 作るもの

| 作るもの | 役割 | 書く場所 | 手順 |
|---|---|---|---|
| Lambda | 処理の本体 | `functions:` と `handler.py` | 1 |
| 実行ロール | Lambda**が**他のサービスを使うための許可 | 自動で作られる（翻訳の権限だけ自分で足す） | 1、2 |
| スキーマ | 呼べる操作と、データの型の一覧 | `schema.graphql` | 3 |
| データソース | つなぎ先（今回はLambda） | `appSync:` の中 | 3 |
| リゾルバ | スキーマの操作とデータソースをつなぐ | `appSync:` の中 | 3 |
| AppSync用のロール | AppSync**が**Lambdaを呼ぶための許可 | 自動で作られる | 3 |
| APIキー | 呼び出すときに付ける鍵（Day4でCognitoに変える） | `appSync:` の中 | 3 |

Day2の `Lambda::Permission` の役目は、AppSyncでは「AppSync用のロール」が受け持つ。

## 進め方

- [ ] 手順1：Serverless FrameworkでLambdaだけデプロイ → `Hello Serverless` が返る
- [ ] 手順2：翻訳の処理と権限を足す → CLIから呼ぶと英語が返る
- [ ] 手順3：AppSyncを足す → GraphQLで呼ぶと英語が返る
- [ ] 手順4：下の「1本追跡シート」を埋める
- [ ] 片付け：コミット → `serverless remove` → メモ

## 1本追跡シート

`translate(text: "こんにちは")` を1回呼んだとき、何が起きるかを自分の言葉で書く。

| 順番 | 通る場所 | 何をしているか | どのファイルに書いたか |
|---|---|---|---|
| 1 | クエリ画面 | `text`と`APIキー`を送る | |
| 2 | スキーマ | `translate`という操作があるか、`text`が文字列かを確認する | `schema.graphql` |
| 3 | リゾルバ | データソースの渡し先を決める | `serverless.yml`|
| 4 | データソース | データの渡し先を定義する | `serverless.yml` |
| 5 | Lambda | スキーマで定義した処理を行う | `day3/handler.py` |
| 6 | Amazon Translate | `lambda`から呼び出されて翻訳を行う | |

## Day4とのつながり

APIキーは、鍵を知っていれば誰でも使える。Day4でCognitoに変えて、**ログインした人だけ**が呼べるようにする。
