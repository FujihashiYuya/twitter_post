---
status: 承認済み
scheduled_at: "2026-12-17T18:00:00+09:00"
category: 技術ログ
thread: true
posted_at:
tweet_ids: []
---

# 投稿文

Railsのcredentialsは、暗号化したYAMLをgitに入れて、鍵だけ外に置く仕組み。

config/credentials.yml.enc は中身が読めないのでコミットできる。復号に使う config/master.key だけ .gitignore に入れる。秘密そのものではなく、秘密を開ける鍵を隠している。

===

.env だと gitignore するので、新しく入った人には手で渡すことになる。

credentialsなら暗号化された状態でリポジトリに入っているので、渡すのは master.key ひとつで済む。値が増えても、渡すものは増えない。

## メタ情報
- 作成日: 2026-12-15
- カテゴリ: 技術ログ
- 備考: スレッド2連。仕組み → .envとの違い。本番での渡し方の回は不要との指示で却下
