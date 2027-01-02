# Day5 セキュリティ：IAM・ヘッダー・脆弱性

## 何をするのか

新しいアプリは作らない。Day1とDay2で作ったものを点検して、より安全に直す。

| 手順 | 守る場所 | 今の状態 | 直したあと |
|---|---|---|---|
| 1 | LambdaのRole（Day2） | アカウント内の**すべての**ログに書ける | **自分のログだけ**に書ける |
| 2 | CloudFront（Day1） | ブラウザへの安全の指示がない | セキュリティヘッダーが付く |
| 3 | npmのパッケージ | 弱点があるか分からない | `npm audit` で分かる |
| 4 | 全体 | - | 自分の点検チェックリストができる |

## 構成図

```mermaid
flowchart LR
    Browser["ブラウザ"]

    subgraph Day1["Day1のスタック"]
        CF["CloudFront"]
        S3["S3"]
        Header["手順2：<br/>セキュリティヘッダー"]
    end

    subgraph Day2["Day2のスタック"]
        Api["API Gateway"]
        Lambda["Lambda"]
        Role["手順1：<br/>Role（最小権限）"]
        Log["ロググループ"]
    end

    Browser --> CF --> S3
    Header -.->|"返事に付ける"| CF
    Browser --> Api --> Lambda
    Role -.->|"できることを決める"| Lambda
    Lambda -->|"書けるのはここだけ"| Log
```

## 最小権限の考え方

許可は、**必要な操作（Action）を、必要な相手（Resource）にだけ**出す。

| 見る場所 | 広すぎる例 | 絞った例 |
|---|---|---|
| `Action` | `s3:*` | `s3:GetObject` |
| `Resource` | `"*"` | 使うバケットやログのARN |

`Resource: "*"` がいつも悪いわけではない。`translate:TranslateText` のように、指定できる相手が用語集などに限られ、普通の翻訳では絞れない操作もある。そのときは、`Action` を絞る。

## セキュリティヘッダー

サーバーが返事に付ける、**ブラウザへの安全の指示**。

| ヘッダー | ブラウザへの指示 | 防ぐもの |
|---|---|---|
| `Strict-Transport-Security` | 次からは必ずHTTPSでつなぐ | 通信の盗み見 |
| `X-Content-Type-Options` | ファイルの種類を勝手に推測しない | 別の種類のファイルを、スクリプトとして実行されること |
| `X-Frame-Options` | ほかのサイトの枠の中に表示しない | 見えないボタンを押させる攻撃（クリックジャッキング） |
| `Referrer-Policy` | 移動先に、元のURLを詳しく教えない | URLに含まれる情報の漏れ |
| `Content-Security-Policy` | 許可した場所のスクリプトだけを動かす | 悪いスクリプトの埋め込み（XSS） |

## 進め方（2時間）

- [ ] 手順1：LambdaのRoleを最小権限に絞る（35分）
- [ ] 手順2：CloudFrontにセキュリティヘッダーを付ける（40分）
- [ ] 手順3：`npm audit` を試す（15分）
- [ ] 手順4：OWASP Top 10を読み、下のチェックリストを書く（25分）
- [ ] 片付け：スタックを削除 → コミット → メモ（5分）

## 点検チェックリスト（自分の言葉で）

| 分野 | 点検すること | 見る場所 |
|---|---|---|
| IAM | "*"は極力使わず、適切な最小限の対象に許可や拒否をつけられているか。Actionも最低限のものをつけているか。 | テンプレートの`Role`、`Action`|
| セキュリティヘッダー | 5つのヘッダーがついているか。CSPで許可した場所のスクリプトだけが動くようになっているか | テンプレートの`ResponseHeadersPolicy`と、それをCloudFrontに繋いでいるか(`ResponseHeadersPolicyId`)。ページを開きDevToolsのNetWorkのレスポンスヘッダー |
| 依存パッケージ | 使用しているパッケージに脆弱性がないか | npmを使っている場合、npm auditで調査する |
| 認証（Day4の復習） | トークンなしで呼ぶと断られるか。管理者用の操作を一般の人ができないか。トークンの期限が長すぎないか | `serverless.yml`の`authentication`,`schema.graphql`の`@aws_auth`、Cognitoの`AccessTokenValidity` |
| S3（Day1の復習） | 指定したCloudFrontからのアクセスのみ許可しているか、HTTPSのみ許可しているか | テンプレートのバケットポリシー |
| WAF（1月に試す） | | |
