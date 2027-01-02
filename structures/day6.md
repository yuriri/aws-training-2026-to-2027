# Day6 構成図：Lambda + Bedrockで要約アプリ

## 何を作るのか

**文字起こしなどの長い文章を送ると、AIが要約して返すAPI**を作る。
Day2の翻訳アプリの「Amazon Translate」を、「Amazon BedrockのAI」に置き換えたもの。

## 構成図

```mermaid
flowchart LR
    User["利用者"]

    subgraph Stack["CloudFormationスタック：yusa-handson-day6"]
        API["API Gateway<br/>POST /summary"]
        Perm{{"Lambda::Permission<br/>API GatewayがLambdaを呼ぶ許可"}}
        Lambda["Lambda（Python）<br/>AIへの指示を作る"]
        Role{{"Role<br/>bedrock:InvokeModel と<br/>自分のログだけ"}}
        Log["ロググループ"]
    end

    Bedrock["Amazon Bedrock<br/>Nova Lite"]

    User -->|"1. 文章を送る"| API
    API -->|"2. 呼び出す"| Lambda
    Lambda -->|"3. 要約を頼む"| Bedrock
    Lambda -->|"使ったトークン数を書く"| Log

    Perm -.->|"2を許可"| Lambda
    Role -.->|"3とログを許可"| Lambda
```

- 実線：処理の流れ（要約は、同じ道を逆にたどって返る）
- 点線：許可

## Day2との違い

| | Day2（翻訳） | Day6（要約） |
|---|---|---|
| 頼む相手 | Amazon Translate | Amazon Bedrock（Nova Lite） |
| Roleの `Action` | `translate:TranslateText` | `bedrock:InvokeModel` |
| Roleの `Resource` | `"*"`（絞れない） | **モデルのARN**（絞れる） |
| 送り方 | `GET`（URLに付ける） | `POST`（本文に入れる）。長い文章を送るため |
| 待つ時間 | 短い | 長め。`Timeout` を延ばす |
| 料金 | 文字数 | トークン数（入力と出力で単価が違う） |

Difyでは外からAWSを呼ぶのでアクセスキーが必要だった。今回はAWSの中のLambdaから呼ぶので、**キーは不要で、Roleだけ**でよい。

## AIに渡すもの

| 項目 | 役割 | Difyでいうと |
|---|---|---|
| `modelId` | どのAIを使うか | モデルの選択 |
| `system` | AIの役割やルール | SYSTEM |
| `messages` | 利用者からの文章 | USER |
| `maxTokens` | 返事の長さの上限。料金の上限にもなる | 最大トークン |
| `temperature` | 低いほど、毎回の答えが安定する | 温度 |

## 進め方（前半：3時間）

- [ ] 手順1：Role + ロググループ + Lambda → Lambdaの画面のテストで要約が返る（80分）
- [ ] 手順1.5：GitHub Actionsで、git pushしたら自動でデプロイされるようにする（40分）
- [ ] 手順2：API Gateway + Permission → APIに文章を送ると要約が返る（50分）
- [ ] 手順3：タイムアウト、トークン数、料金を確認する（30分）
- [ ] 片付け：スタックを削除 → コミット → メモ（20分）

## 測ったこと（自分で書く）

| 送った文章 | 入力トークン | 出力トークン | かかった時間 | 料金の目安 |
|---|---|---|---|---|
| 短い文章 | 108 | 93 |	0.74秒 | 約0.000035ドル |
| 長い文章 | 667 | 305 | 1.58582秒 | 0.00014ドル |
