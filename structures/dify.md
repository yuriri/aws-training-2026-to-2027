# 12/31 構成図：Dify入門（Dify + Bedrock + Lambda）

## 何を作るのか

Difyは、AIアプリを**画面の操作で組み立てる**サービス。
今日は、Difyから自分のAWS（BedrockとLambda）を呼ぶワークフローを1つ作る。

## 構成図

```mermaid
flowchart LR
    User["使う人<br/>（ブラウザ）"]

    subgraph Dify["Dify Cloud"]
        Flow["ワークフロー"]
        Http["HTTP Requestノード"]
        LLM["LLMノード"]
    end

    subgraph AWS["自分のAWSアカウント"]
        Api["API Gateway"]
        Lambda["Lambda（Day2と同じ）"]
        Translate["Amazon Translate"]
        Bedrock["Bedrock<br/>（AIモデル）"]
    end

    User -->|"1. 日本語を入力"| Flow
    Flow --> Http
    Http -->|"2. GET /hello?text=..."| Api
    Api --> Lambda
    Lambda --> Translate
    Http -->|"3. 英語の結果を渡す"| LLM
    LLM -->|"4. IAMユーザーのキーで呼ぶ"| Bedrock
```

## Difyの3つの言葉

| 言葉 | 役割 |
|---|---|
| アプリ | 作るものの単位。チャットボットもワークフローもアプリの種類 |
| ワークフロー | 処理の箱（ノード）を線でつないで、順番に動かす |
| ナレッジ | AIに読ませる資料。質問に関係する部分を探して、AIに渡す |

## 進め方（3時間）

- [ ] 手順1：Dify Cloudでチャットボットを1つ作る（30分）
- [ ] 手順2：専用のIAMユーザーを作り、BedrockをDifyにつなぐ（40分）
- [ ] 手順3：Day2のスタックを作り直し、HTTP Requestノードから呼ぶ（40分）
- [ ] 手順4：認証の4段階の図を、自分で書く（下の欄）
- [ ] 片付け：キーを無効化 → スタックを削除 → 残りを確認 → メモ（手順4と合わせて30分）
- [ ] 最後に：Day1〜4と今日の全体の復習（クイズ形式、20〜30分）

## 守ること

- アクセスキーは、Difyの設定画面にだけ貼る。ファイル、Git、チャットには書かない
- 仕事の情報や、本物のトークンは入れない
- 作ったURLは、知っている人なら誰でも呼べる。終わったら必ず削除する

## 自分の言葉で

| 言葉 | 触ってみて分かったこと |
|---|---|
| アプリ | 設定内容の概要がわかった |
| ワークフロー | 順々に処理していきそれぞれの詳細が設定できることがわかった |
| ナレッジ | 1ファイルをアップしただけなのでまだよくわかってない |

## 認証の4段階（自分の図）
```mermaid
sequenceDiagram
    participant U as ユーザー
    participant C as Cognito
    participant A as AppSync
    participant L as Lambda

    U->>C: ユーザー名とパスワードを送る(ログイン)
    C->>C: 名簿（ユーザープール）と照合する
    C-->>U: 【発行】クエリと一緒にトークンを発行する
    U->>A: 【運搬】トークンを送る
    A->>A: 【検証】ユーザープールと署名と有効期限を確認する
    A->>A: 【認可】権限があれば操作を許可する
    A->>L: 処理をするよう命令する
    L-->>U: 英語が返る（AppSyncを通る）
```
