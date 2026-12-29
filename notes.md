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
