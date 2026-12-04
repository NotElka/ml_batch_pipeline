import sqlite3

DB_PATH = "iris.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS input_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sepal_length REAL NOT NULL,
            sepal_width REAL NOT NULL,
            petal_length REAL NOT NULL,
            petal_width REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY,
            prediction TEXT NOT NULL,
            prediction_timestamp TEXT NOT NULL,
            FOREIGN KEY (id) REFERENCES input_data (id)
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM input_data")
    count = cursor.fetchone()[0]

    if count == 0:
        sample_rows = [
            (5.1, 3.5, 1.4, 0.2),  
            (4.9, 3.0, 1.4, 0.2),  
            (6.0, 2.9, 4.5, 1.5),  
            (5.7, 2.8, 4.1, 1.3),  
            (6.7, 3.1, 5.6, 2.4),  
            (6.3, 3.3, 6.0, 2.5),  
        ]
        cursor.executemany(
            """
            INSERT INTO input_data (sepal_length, sepal_width, petal_length, petal_width)
            VALUES (?, ?, ?, ?)
            """,
            sample_rows,
        )

    conn.commit()
    conn.close()
if __name__ == "__main__":
    init_db()