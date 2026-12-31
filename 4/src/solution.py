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

def get_order_sum(conn, month):
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            """
            SELECT
                c.customer_name,
                SUM(o.total_amount) AS total_sum
            FROM customers AS c
            JOIN orders AS o
                ON c.customer_id = o.customer_id
            WHERE EXTRACT(MONTH FROM o.order_date) = %s
            GROUP BY c.customer_id, c.customer_name
            ORDER BY c.customer_id
            """,
            (month,)
        )

        rows = cur.fetchall()

        return "\n".join(
            f"Покупатель {row['customer_name']} совершил покупок на сумму {row['total_sum']}"
            for row in rows
        )

# END
