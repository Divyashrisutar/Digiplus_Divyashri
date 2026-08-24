import sqlite3


DATABASE_NAME = "logs.db"


def create_database():

    connection = sqlite3.connect(
        DATABASE_NAME
    )

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            ip_address TEXT,

            status INTEGER,

            message TEXT,

            anomaly_score REAL,

            flagged INTEGER,

            reason TEXT

        )
    """)

    connection.commit()

    connection.close()


def save_logs(df):

    connection = sqlite3.connect(
        DATABASE_NAME
    )

    for _, row in df.iterrows():

        connection.execute("""
            INSERT INTO logs
            (
                timestamp,
                ip_address,
                status,
                message,
                anomaly_score,
                flagged,
                reason
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            str(row["timestamp"]),
            row["ip_address"],
            int(row["status"]),
            row["message"],
            float(row["anomaly_score"]),
            int(row["flagged"]),
            row["reason"]
        ))

    connection.commit()

    connection.close()


def get_logs():

    connection = sqlite3.connect(
        DATABASE_NAME
    )

    df = __import__("pandas").read_sql_query(
        "SELECT * FROM logs",
        connection
    )

    connection.close()

    return df