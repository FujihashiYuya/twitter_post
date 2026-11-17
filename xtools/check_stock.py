"""投稿の在庫（承認済み・未投稿）の残量を数える。

post.yml から毎回呼ばれ、残量がしきい値を下回ったら GitHub Issue を立てるための
判定材料を GITHUB_OUTPUT 形式で標準出力に書き出す。

在庫＝status が 承認済み で tweet_ids が空のもの。scheduled_at が過去のもの
（＝次回起動で投稿されるぶん）も在庫に含める。
"""

import argparse
from datetime import datetime, timezone, timedelta
from pathlib import Path

from xtools import postfile

JST = timezone(timedelta(hours=9))
REPO_ROOT = Path(__file__).resolve().parent.parent
POST_DIR = REPO_ROOT / "post"


def remaining_posts(post_dir=POST_DIR) -> list:
    """承認済みで未投稿の PostFile を scheduled_at 順で返す。"""
    out = []
    for path in sorted(Path(post_dir).glob("*.md")):
        try:
            post = postfile.parse_post(path)
        except Exception:
            # 壊れたファイルで在庫チェックごと落とさない
            continue
        if post.status == postfile.STATUS_APPROVED and not post.tweet_ids:
            out.append(post)
    out.sort(key=lambda p: (p.scheduled_at is None, p.scheduled_at))
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description="承認済み・未投稿の在庫を数える")
    parser.add_argument("--threshold", type=int, default=3, help="これを下回ったら low=true")
    parser.add_argument("--post-dir", default=str(POST_DIR))
    args = parser.parse_args(argv)

    posts = remaining_posts(args.post_dir)
    count = len(posts)
    dated = [p for p in posts if p.scheduled_at]
    last = max(p.scheduled_at for p in dated).strftime("%Y-%m-%d") if dated else "なし"

    print(f"count={count}")
    print(f"last_scheduled={last}")
    print(f"low={'true' if count < args.threshold else 'false'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
