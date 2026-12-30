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

## 復習（12/30）クイズで気づいたこと

### 認証の4段階（何も見ずに書けた）
- 発行：Cognitoがトークンを発行する
- 運搬：ユーザー（curl）がクエリにトークンを付けてAppSyncに送る
- 検証：AppSyncがトークンのユーザープール、期限、署名を検証する
- 認可：AppSyncが、その操作をそのユーザーがしていいか判断する

### 第1問（Day1）S3は、CloudFrontからのリクエストだけをどうやって許可している？
- **自分の答え**：S3のポリシーで、CloudFront経由のものだけ許可（半分正解。OACが抜けていた）
- **正解**：次の2つが必要
  - OAC（CloudFront側）：S3へのリクエストに署名を付ける
  - バケットポリシー（S3側）：署名を見て、自分のCloudFrontなら許可する
- **気づいたこと**
  - 名乗る側と確認する側の両方が必要。片方だけでは403になる
  - OACは作るだけでは効かない。CloudFrontの `OriginAccessControlId` でつなぐ
  - `Principal` で「CloudFrontか」、`SourceArn` で「自分のCloudFrontか」を確認する

### 第2問（Day2）RoleとPermission、足りないのはどちら？
- **問題と答え**（両方正解）
  - A：URLを開くと、Lambdaが動く前にエラー → `Lambda::Permission` が足りない
  - B：Lambdaは動いたが、Translateを呼ぶところでエラー → 実行ロールの権限が足りない
- **気づいたこと**
  - Bの理由は向きが逆だった。Lambdaは、Roleで許可を**もらう側**、Permissionで呼び出しを**許可する側**
  - 書く場所も逆。RoleはLambda側に `Role:` で、PermissionはPermission側に `FunctionName:` で書く
  - Lambdaが複数あれば、Permissionもそれぞれに書く

### 第3問（Day3）`serverless.yml` の名前のつながり
- **問題**：関数が `honyaku`（`handler: main.run`）、データソースが `honyakuLambda` のとき、それぞれに何を書く？
- **答え**（全問正解）
  - `functionName`：`honyaku`（`functions:` の下に付けた名前）
  - `dataSource`：`honyakuLambda`（`dataSources:` の下に付けた名前）
  - `handler: main.run`：`main.py` の `run` 関数
- **気づいたこと**
  - 上で自分が付けた名前を、下で指定しているだけ
  - 呼ばれる順番：`Query.translate` → `honyakuLambda` → `honyaku` → `main.py` の `run`

### 第4問（Day4）発行、運搬、検証、認可のどの段階？
- **問題と答え**
  - A：パスワードを間違えて、トークンをもらえなかった → 発行（正解）
  - B：昨日のトークンで呼んだら `UnauthorizedException` → 認可と答えたが、正解は**検証**（期限切れ）
  - C：トークンは本物で期限内だが、「管理者だけ」と断られた → 認可（正解。ただし理由が違った）
- **気づいたこと**
  - Cの理由は、ユーザープールの違いではなく、その人に権限がないから。ユーザープールが違う場合は、検証で止まる
  - 管理者だけに絞るなら、`schema.graphql` に `@aws_auth` を書く（Day4では書いていない）
  - 管理者かどうかは、Cognitoがトークンにグループ名を入れて運ぶ。自分で書いて送るのではない

### 第5問（Day4）検証と認可、どちらで止まった？
- **問題と答え**（両方正解）
  - D：トークンの `exp` を1年後に書き換えて送った → 検証
  - E：一般社員が「全社員の給料を見る」を押した → 認可
- **気づいたこと**
  - 断られた理由がトークンの問題なら検証、人の権限の問題なら認可
  - Dの正確な理由は、署名が書き換えた中身と合わないから。保存したトークンと見比べているのではない

### 第6問（Day4）ログインから英語が返るまでの順番
- **自分の答え**：「トークンを付けて送る」を、AppSyncの確認より後にしていた。2回目は「どのLambdaを呼ぶか決める」から始まると答えた
- **正解**
  1. ユーザー名とパスワードを送る
  2. Cognitoがトークンを発行する
  3. **クエリにトークンを付けて送る**（2回目はここから）
  4. AppSyncがトークンの署名と期限を確認する
  5. リゾルバとデータソースが、どのLambdaを呼ぶかを決める
  6. LambdaがAmazon Translateを呼ぶ
- **気づいたこと**
  - 運搬は検証の前。送らないと確認できない
  - ログインは1回、トークンの確認は毎回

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
