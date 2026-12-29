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