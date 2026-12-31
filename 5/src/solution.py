import psycopg
from psycopg.rows import dict_row


conn = psycopg.connect(
    host="127.0.0.1",
    port=5432,
    user="python_sql_user",
    password="python_sql_password",
    dbname="python_sql_db",
    row_factory=dict_row,
)


# BEGIN (write your solution here)

def create_post(conn, post):
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            """
            INSERT INTO posts (title, content, author_id)
            VALUES (%s, %s, %s)
            RETURNING id
            """,
            (post["title"], post["content"], post["author_id"])
        )
        return cur.fetchone()["id"]


def add_comment(conn, comment):
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            """
            INSERT INTO comments (post_id, author_id, content)
            VALUES (%s, %s, %s)
            RETURNING id
            """,
            (comment["post_id"], comment["author_id"], comment["content"])
        )
        return cur.fetchone()["id"]


def get_latest_posts(conn, count):
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            """
            SELECT
                p.id,
                p.title,
                p.content,
                p.author_id,
                p.created_at
            FROM posts AS p
            ORDER BY p.created_at DESC, p.id DESC
            LIMIT %s
            """,
            (count,)
        )
        posts = cur.fetchall()

        for post in posts:
            cur.execute(
                """
                SELECT id, post_id, author_id, content, created_at
                FROM comments
                WHERE post_id = %s
                ORDER BY created_at ASC, id ASC
                """,
                (post["id"],)
            )
            post["comments"] = cur.fetchall()

        return posts
# END
