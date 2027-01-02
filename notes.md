# AWS特訓メモ

## Day1（12/26）CloudFormation + CloudFront
- 分かったこと：CloudFormationのテンプレートの書き方、aws cliでのdeployやdeleteや確認方法
- つまづいたこと：テンプレートのResourceとResourcesの書き方などの文法的な部分、awsのコンソールとcliの確認方法をどうやって見るかを聞かないとわからなかった
- まだ分からないこと：cliの操作方法ちょっと確認した方がいいかも
- 明日やること：Lambda、API Gateway、実行ロールをCloudFormationで書く

## Day2（12/27-29）AWS：API Gateway + Lambda + IAM
- 分かったこと：
  - CloudFormationでのAPI Gateway、Lambdaの書き方、
  - RoleとPermissionの違い：Roleは何をしていいか、Permissionは誰が呼ぶか
  - Principalはそのアクションやリクエストを実行する主体のこと、サービス名などの多くは`サービス名.amazonaws.com`と決まっている
- つまずいたこと

## Day3（12/30） AWS：Serverless Framework + AppSync
- 分かったこと：Serverlessのテンプレートの書き方、AppSyncからGraphQLを呼ぶ方法、クエリを送る方法、schema.graphqlの意味
- つまづいたこと：テンプレートでのIDとかの呼び方の書き方がよくわからなかった

## Day4 セキュリティ：認証
- 分かったこと：Cognitoでの認証の流れ
- つまづいたこと：認証の流れの何をみて何をしているかがよくわからなかったので都度聞いた、コマンドでログインしたりしたがコマンドの中身がよくわからなかった


## Dify入門・軽い復習
- 分かったこと:Difyアプリ作成の流れ、チャットボットとワークフローの流れ、AWS Bedrockとday2で作った翻訳機能との連携、認証の流れについて
- つまづいたこと:
 - difyのLLMの設定でエラーが出た、AmazonBedrockの設定で色々必要だった
 - RoleとPermissionについて、Roleは自分がする方、permissionは自分が呼ばれる方というのがなかなか覚えられなかった。また、CloudfrontのOACとS3のバケットポリシーもごっちゃになったが、OACはロール的なもの、バケットポリシーはパーミッション的なもののようだ
- まだ分からないこと：difyのプラグイン？とかモデルプロバイダとか色々あってどこで何をするか覚えきれていない
- 明日やること：全体的に復習する

## Day5 セキュリティ：IAM・ヘッダー・脆弱性
- 分かったこと:ロググループを作成しそのロググループだけに書き込む許可を与える方法、セキュリティヘッダーの設定と確認方法、npm脆弱性確認
- つまづいたこと:認証方法のトークンの詳細をまだ覚えていない
- 明日やること:復習とAI開発かなぁ

## Day6 AI開発：Lambda + Bedrock GitHub自動デプロイ 前半
- 分かったこと:GitHubで自動デプロイの仕組みと設定方法、AI出力アプリの作り方
- つまづいたこと:デプロイ用のテンプレートの流れの細かい部分がわからなかったが確認できた
- 明日やること:復習とAI開発かなぁ

## 復習（12/30、12/31）クイズで気づいたこと

| テーマ | 12/30 | 12/31 |
|---|---|---|
| S3とCloudFront（Day1） | △ OACが抜けていた | ✕ **もう一度読み返す** |
| RoleとPermission（Day2） | ○ 理由の向きが逆 | ✕ 逆に答えた → ◎ 次の問題で全問正解 |
| AppSyncのつながり（Day3） | ◎ | △ 最後の2つの順番が逆 |
| 認証の4段階（Day4） | △ 期限切れと順番で間違えた | ◎ 全問正解 |
| DifyとAWS（12/31） | - | ○ APIにキーがいらない理由を間違えた |

### S3とCloudFront（Day1）

**覚えること**

- S3のURLを直接開くと**見られない**（403）。CloudFrontを通ったときだけ見られる
- CloudFrontのURLで403が出たら、次の2つを確認する。両方そろわないと表示されない

| | 書く側 | すること | つなぎ方 |
|---|---|---|---|
| OAC | CloudFront | S3へのリクエストに署名を付ける | CloudFrontの `OriginAccessControlId` でOACを指す |
| バケットポリシー | S3 | 署名を見て、自分のCloudFrontなら許可する | ポリシーの `Bucket` でバケットを指す |

- `Principal` で「CloudFrontか」、`SourceArn` で「自分のCloudFrontか」を確認する

**間違えたところ**

- 12/30：S3のポリシーだけを答えて、OACが抜けていた
- 12/31：S3のURLを直接開いても「表示される」と答えた。直接だとCloudFrontを通らないので、署名がなく拒否される
- 12/31：403で確認する場所を「パーミッションとロール」と答えた。それはLambdaで使うもの

### RoleとPermission（Day2）

**覚えること**：Lambdaを主語にして、矢印の向きを考える

| Lambdaが… | 書くもの | たとえ | 許可する内容の例 | つなぎ方 |
|---|---|---|---|---|
| **する**（矢印が出ていく） | Role | 社員証（行ける場所） | `s3:GetObject`、`translate:TranslateText` | Lambdaの `Role:` でロールを指す |
| **呼ばれる**（矢印が入ってくる） | Permission | 受付の来客リスト（来てよい人） | `lambda:InvokeFunction` | Permissionの `FunctionName:` でLambdaを指す |

- どちらも**Lambdaに関する設定**。同じアカウントなら、API GatewayやS3の側に許可は書かない
- URLを開いてLambdaが動く前にエラー → Permissionが足りない
- Lambdaは動いたが、Translateを呼ぶところでエラー → Roleの権限が足りない
- Lambdaが複数あれば、Permissionもそれぞれに書く
- OACはRoleに、バケットポリシーはPermissionに似ている（頼む側に書くか、頼まれる側に書くか）

**クイズの例**（12/31、全問正解）

| すること | 答え |
|---|---|
| LambdaがBedrockで要約する | Role（`bedrock:InvokeModel`） |
| S3にファイルが置かれたら、S3がLambdaを動かす | Permission（`Principal: s3.amazonaws.com`） |
| LambdaがS3にファイルを保存する | Role（`s3:PutObject`） |

**間違えたところ**

- 12/30：理由の向きが逆だった。LambdaはRoleで許可を**もらう側**、Permissionで呼び出しを**許可する側**
- 12/31：「API Gateway → Lambda → S3」で、RoleとPermissionを逆に答えた

### AppSyncのつながり（Day3）

**覚えること**：上で自分が付けた名前を、下で指定しているだけ

| 順番 | 部品 | 役割 | 次へのつなぎ方 |
|---|---|---|---|
| 1 | スキーマ | そのクエリがあるか、型が合うかを確認する | `Query.translate` |
| 2 | リゾルバ | どのデータソースを使うかを決める | `dataSource: translateLambda` |
| 3 | データソース | 実際の行き先（どのLambdaか）を知っている | `functionName: translate` |
| 4 | Lambda | 処理をする | `handler: handler.translate`（ファイル名.関数名） |

- `text: String!` の `!` は必須の印。付けずに送るとスキーマで止まり、Lambdaは動かない

**間違えたところ**

- 12/31：データソースとLambdaの順番を逆にした。データソースは**行き先の登録**なので、Lambdaの前

### 認証の4段階（Day4）

**覚えること**

| 段階 | 誰が | 何をするか | ここで止まる例 |
|---|---|---|---|
| 発行 | Cognito | 名簿（ユーザープール）と照合して、トークンを発行する | パスワードを間違えた |
| 運搬 | ユーザー（curlやアプリ） | クエリにトークンを付けて、AppSyncに送る | トークンを付け忘れた |
| 検証 | AppSync | ユーザープール、期限、署名を確認する | 期限切れ、`exp` の書き換え、別のユーザープールのトークン |
| 認可 | AppSync | その操作をその人がしてよいか判断する | 一般社員が管理者用の操作をした |

- 断られた理由が**トークンの問題なら検証**、**人の権限の問題なら認可**
- `exp` を書き換えると、署名が中身と合わなくなるので見つかる。保存したトークンと見比べているのではない
- 管理者だけに絞るなら、`schema.graphql` に `@aws_auth` を書く（Day4では書いていない）。管理者かどうかは、Cognitoがトークンにグループ名を入れて運ぶ

**ログインから英語が返るまで**

1. ユーザー名とパスワードを送る（これがログイン）
2. Cognitoが照合して、トークンを発行する
3. **クエリにトークンを付けて送る**（2回目はここから）
4. AppSyncがトークンを確認する（検証と認可）
5. リゾルバとデータソースが、どのLambdaを呼ぶかを決める
6. LambdaがAmazon Translateを呼ぶ

ログインは1回、トークンの確認は毎回。

**間違えたところ**

- 12/30：期限切れのトークンを「認可」と答えた。正解は検証
- 12/30：「管理者だけ」と断られた理由を、ユーザープールの違いだと考えた。それは検証で止まる
- 12/30：運搬を、AppSyncの確認より後にしていた。送らないと確認できない
- 12/31：図に「ログイン後トークンをリクエストする」と書いた。ログインとトークンのお願いは同時

### DifyとAWS（12/31）

**覚えること**

| | HTTPリクエスト → API Gateway | LLM → Bedrock |
|---|---|---|
| キー | いらない | いる（IAMユーザーのアクセスキー） |
| 理由 | APIに認証を設定していないので、URLを知っていれば誰でも呼べる | AWSが、誰からの呼び出しかと、その許可を確認する |

- Difyに登録したキーは、Bedrockを呼ぶときだけ使われる
- 許可したのは、Nova Liteを**呼び出す**こと（`InvokeModel`）だけ。キーが漏れても、S3は見られない（最小権限）
- アクセスキーには期限がない。使い終わったら、自分で無効化して削除する

**間違えたところ**

- 12/31：APIをキーなしで呼べた理由を「Difyでキーを登録しているから」と答えた

## Difyでつまづいたこと（12/31）

| つまづいたこと | 原因、答え |
|---|---|
| `The provided model identifier is invalid` | モデルの初期値が東京に合わない。`Nova Lite V1` と、Cross-Region Inferenceの `disabled` に変える |
| 直したのに、ワークフローで同じエラーが出た | モデルの設定はノードごと。LLMノードでも変える |
| `A conversation must start with a user message` | プロンプトをSYSTEMにだけ書いていた。HTTPリクエストの `body` は**USER**に入れる |
| Bedrockのキーを入れる欄が見つからない | プラグインは入れるだけ。キーは「設定」→「モデルプロバイダー」で入れる |
| ボディは `none` でよい？ | よい。`GET` の値は「パラメータ」に入れる |
| 「開始」と「終了」のノードがない | 今の名前は「ユーザー入力」と「出力」 |
| 128Kはクレジット？ | 違う。一度に読める文章の量（トークン数） |
| セキュリティ認証情報は、Secrets Manager？ | 違う。前者はIAMユーザーの鍵を発行する画面、後者は秘密の値をしまうサービス |

**Difyの画面のどこで何をするか**

| 場所 | すること |
|---|---|
| プラグイン | 使えるサービスを増やす（Amazon Bedrockなど） |
| モデルプロバイダー | そのサービスのキーを入れる |
| 各アプリ、各LLMノード | どのモデルを使うかと、細かい設定を選ぶ |

## 質問と回答

### Day1：CloudFormation、S3、CloudFront

**Q. スタックとは？**
テンプレート（設計図）から作った、AWSリソース一式のまとまり。まとめて作成、更新、削除できる。リージョンごとに別物。

**Q. `Resources:` と `Resource:` の違いは？**
`Resources:` はCloudFormationの「何を作るか」の一覧。`Resource:` はIAMポリシーの「何に対する許可か」。`PolicyDocument:` より中は、IAMポリシーの書き方になる。

**Q. IAMポリシー以外の「リソース」は？**
サービスごとに意味が違う。`AWS::ApiGateway::Resource` はURLのパス、`serverless.yml` の小文字の `resources:` はCloudFormationを直接書く場所。

**Q. `Outputs` とは？**
デプロイ後に知りたい値（URLやIDなど）を表示させる項目。書かなくてもデプロイはできる。秘密の値は書かない。

**Q. バケットの `RegionalDomainName` はどこで確認する？**
調べなくてよい。`!GetAtt バケット.RegionalDomainName` と書けば、デプロイ時に入る。

**Q. `validate-template` は何をしている？**
文法だけを確認する。何も作られない。項目名の間違いやポリシーの中身の間違いは見つからない。

**Q. CloudFrontのURLはどこで分かる？**
コンソールの「ディストリビューションドメイン名」か、`Outputs`。「ドメインと証明書」が「ドメインなし」なのは、独自ドメインを設定していないだけで正常。

**Q. 削除の3つのコマンドは何をしている？**
バケットを空にする → スタックの削除を始める → 終わるまで待つ。中身が入ったバケットは削除できないので、先に空にする。

**Q. OACはどこに書いた？**
2か所。`AWS::CloudFront::OriginAccessControl` で作り、CloudFrontの `OriginAccessControlId` でつなぐ。

**Q. 自分のCloudFrontかどうかは、どう判断する？**
バケットポリシーの2段階。`Principal` でCloudFrontというサービスか、`AWS:SourceArn` で自分のディストリビューションかを確認する。

### Day2：API Gateway、Lambda、IAM

**Q. `!GetAtt ロール.Arn` は、書いていない `Arn` の何を参照している？**
リソースを作ったあとに、AWSが自動で付ける値。取れる値は、公式ドキュメントの「Return values」に載っている。

**Q. RoleとPermissionの違いは？**
Roleは、Lambdaが**何をしてよいか**。Permissionは、Lambdaを**誰が呼んでよいか**。

**Q. `Action: lambda:InvokeFunction` の意味は？**
「Lambda関数を実行する」という操作。`サービス名:操作名` の形で書く。

**Q. `Principal: apigateway.amazonaws.com` は毎回確認する？**
確認する、または過去のテンプレートから写すのが普通。覚えるのは「誰に許可するか」という考え方。

**Q. テンプレートの項目は、コンソールの設定と同じ？毎回思い出す？**
中身は基本的に同じ。コンソールが裏で自動で作るもの（ロールやPermissionなど）も自分で書く。思い出すのではなく、見本を直して書く。

**Q. Lambdaが複数あるとき、Permissionはどう紐づく？**
1つのPermissionに、Lambdaは1つ。`FunctionName` で指定する。ロールは複数のLambdaで使い回せるが、分けるほうが安全。

### Day3：Serverless Framework、AppSync

**Q. `npx serverless invoke -f hello` の意味は？**
デプロイ済みのLambda `hello` を1回実行して、結果を表示する。`-f` で指定するのは、`functions:` の下に付けた名前。

**Q. `schema.graphql` は何をする？**
型定義と、呼べる操作のメニュー表。処理は書かない。処理は `handler.py`、つなぐのは `resolvers`。

**Q. `appSync:` の中はどうつながっている？**
名前の一致でつながる。`Query.translate` → `dataSource` → `functionName` → `handler`（ファイル名.関数名）

**Q. `kind: UNIT` とは？**
1つのデータソースを呼んで終わる方式。`PIPELINE` は、複数の処理を順番に実行する。

**Q. AppSyncのクエリ画面とは？**
コンソールにある、開発者用のテスト画面。実際のアプリでは、Vueなどの画面が同じクエリを送る。

### Day4：Cognito、認証

詳しくは `structures/day4.md` の「備忘録」にある。

**Q. トークンの「真ん中の部分」とは？**
JWTは `ヘッダー.中身.署名`。その2番目で、`iss`、`exp`、`sub` が入っている。

**Q. `exp` はいつ決まる？**
ログインしたときに、Cognitoが計算する。何も書かなければ1時間後。

**Q. JWTの署名はどこで確認している？**
AppSyncの中で自動。Cognitoの公開鍵で確認する。

**Q. トークンを付けるクエリとは？**
`text` などを送る、AppSyncへのお願いの文。トークンはクエリの中ではなく、横（`Authorization` ヘッダー）に付ける。

**Q. 管理者だけに限定するのはどこ？管理者かどうかはどこで送る？**
限定するのは `schema.graphql` の `@aws_auth(cognito_groups: ["admin"])`。管理者かどうかは、Cognitoのグループ名がトークンに自動で入る。Day4では設定していない。

**Q. コマンドは覚えないといけない？ほかの方法は？**
覚えなくてよい。`commands.md` から探す。見る、試すだけなら、コンソールでもできる。
