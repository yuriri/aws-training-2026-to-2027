# Day2 構成図：API Gateway + Lambda + IAM

## 何を作るのか

**日本語を送ると、英語に翻訳して返すAPI**を作る。
ハンズオンで画面から作ったものを、CloudFormationで書き直す。

## 構成図

```mermaid
flowchart LR
    User["ブラウザ / curl"]

    subgraph Stack["CloudFormationスタック：yusa-handson-day2"]
        API["API Gateway<br/>URLの受付"]
        Perm{{"Lambda::Permission<br/>API GatewayがLambdaを呼ぶ許可"}}
        Lambda["Lambda（Python）<br/>処理の本体"]
        Role{{"実行ロール（IAM Role）<br/>Lambdaが他のサービスを使う許可"}}
    end

    Logs["CloudWatch Logs<br/>ログ"]
    Translate["Amazon Translate<br/>翻訳"]

    User -->|"1. リクエスト"| API
    API -->|"2. 呼び出す"| Lambda
    Lambda -->|"3. 翻訳を頼む"| Translate
    Lambda -->|"ログを書く"| Logs

    Perm -.->|"2を許可"| Lambda
    Role -.->|"3とログを許可"| Lambda
```

- 実線：リクエストや処理の流れ（翻訳結果は、同じ道を逆にたどって返る）
- 点線：許可

## 作るもの

| 作るもの | 役割 | CloudFormationのType | 手順 |
|---|---|---|---|
| 実行ロール | Lambda**が**他のサービスを使うための許可 | `AWS::IAM::Role` | 1 |
| Lambda | 処理の本体 | `AWS::Lambda::Function` | 1 |
| API Gateway | URLを用意して、リクエストをLambdaに渡す | `AWS::ApiGatewayV2::Api` など | 2 |
| Permission | API Gateway**が**Lambdaを呼ぶための許可 | `AWS::Lambda::Permission` | 2 |

Amazon TranslateとCloudWatch Logsは、テンプレートには書かない（AWSにあるサービスを使うだけ）。

## 進め方

- [ ] 手順1：実行ロール + Lambda → CLIから呼ぶと `Hello Lambda` が返る
- [ ] 手順2：API Gateway + Permission → URLを開くと `Hello Lambda` が返る
- [ ] 手順3：翻訳の処理と、実行ロールに翻訳の権限を足す → 日本語を送ると英語が返る
- [ ] 片付け：コミット → スタック削除 → メモ

## Day1とのつながり

Day3で、Day1のCloudFrontから `/api/*` へのアクセスを、このAPI Gatewayに振り分ける。
