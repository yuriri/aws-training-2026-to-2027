# コマンドメモ

覚えなくてよい。やりたいことから探して、名前の部分を置き換えて使う。

## 作業を始めるとき

| やりたいこと | コマンド |
|---|---|
| AWSにログインする | `aws login` |
| どのアカウントか確認する | `aws sts get-caller-identity` |
| リージョンを確認する | `aws configure get region` |
| リージョンを東京に変える | `aws configure set region ap-northeast-1` |

## CloudFormation（Day1、Day2）

`template.yml` とスタック名 `my-stack` を置き換える。

テンプレートの文法を確認する（何も作られない）

```bash
aws cloudformation validate-template --template-body file://template.yml
```

デプロイする（IAMロールを作らないなら、`--capabilities` 以降は不要）

```bash
aws cloudformation deploy --template-file template.yml --stack-name my-stack --capabilities CAPABILITY_IAM
```

`Outputs` の値を見る

```bash
aws cloudformation describe-stacks --stack-name my-stack --query 'Stacks[0].Outputs' --output table
```

失敗した理由を見る（一番古い時刻のものが本当の原因）

```bash
aws cloudformation describe-stack-events --stack-name my-stack --query "StackEvents[?contains(ResourceStatus,'FAILED')].[Timestamp,LogicalResourceId,ResourceStatusReason]" --output table
```

スタックを削除して、終わるまで待つ

```bash
aws cloudformation delete-stack --stack-name my-stack
aws cloudformation wait stack-delete-complete --stack-name my-stack
```

残っているスタックを一覧で見る

```bash
aws cloudformation describe-stacks --query 'Stacks[].[StackName,StackStatus]' --output table
```

## S3、CloudFront（Day1）

| やりたいこと | コマンド |
|---|---|
| ファイルをアップロードする | `aws s3 cp index.html s3://バケット名/` |
| 中身を一覧で見る | `aws s3 ls s3://バケット名` |
| 中身を全部消す（元に戻せない） | `aws s3 rm s3://バケット名 --recursive` |
| CloudFrontのキャッシュを消す | `aws cloudfront create-invalidation --distribution-id ID --paths "/*"` |

## Serverless Framework（Day3、Day4）

`serverless.yml` があるフォルダで実行する。

| やりたいこと | コマンド |
|---|---|
| デプロイする | `npx serverless deploy` |
| URLや `Outputs` を見る | `npx serverless info --verbose` |
| Lambdaを呼び出す | `npx serverless invoke -f 関数名` |
| Lambdaのログを見る | `npx serverless logs -f 関数名` |
| 全部削除する | `npx serverless remove` |

データを渡してLambdaを呼び出す

```bash
npx serverless invoke -f translate -d '{"arguments":{"text":"こんにちは"}}'
```

## Cognito + AppSync（Day4）

上から順に、同じターミナルで実行する。値は `npx serverless info --verbose` で調べる。
パスワードとトークンは、このファイルに書かない。

1. 値を変数に入れる

```bash
API_URL="AppSyncのURL"
USER_POOL_ID="UserPoolIdの値"
CLIENT_ID="ClientIdの値"
```

2. パスワードを変数に入れる（この行だけ貼る → 打つ → Enter。画面には出ない）

```bash
printf "パスワード: "; read -s PASSWORD; echo
```

3. ユーザーを作る

```bash
aws cognito-idp admin-create-user --user-pool-id "$USER_POOL_ID" --username yusa-test --message-action SUPPRESS
```

4. パスワードを設定する（8文字以上、大文字・小文字・数字・記号を含む）

```bash
aws cognito-idp admin-set-user-password --user-pool-id "$USER_POOL_ID" --username yusa-test --password "$PASSWORD" --permanent
```

5. ログインして、トークンを変数に入れる（標準では1時間で切れる）

```bash
TOKEN=$(aws cognito-idp initiate-auth --client-id "$CLIENT_ID" --auth-flow USER_PASSWORD_AUTH --auth-parameters USERNAME=yusa-test,PASSWORD="$PASSWORD" --query 'AuthenticationResult.AccessToken' --output text)
```

6. トークンを付けてAPIを呼ぶ

```bash
curl -s "$API_URL" -H "Content-Type: application/json" -H "Authorization: $TOKEN" -d '{"query":"query T($t: String!) { translate(text: $t) { output } }","variables":{"t":"こんにちは"}}'
```

7. トークンの中身を見る

```bash
echo "$TOKEN" | python3 -c 'import sys,json,base64; p=sys.stdin.read().split(".")[1]; print(json.dumps(json.loads(base64.urlsafe_b64decode(p+"="*(-len(p)%4))),indent=2))'
```

8. `exp` の数字を日時に直す

```bash
date -r 1234567890
```

## 忘れたとき

- 前に実行したコマンドを探す：`Ctrl + R` を押して、単語を打つ
- できることの一覧を見る：`aws cognito-idp help`（`q` で閉じる）
