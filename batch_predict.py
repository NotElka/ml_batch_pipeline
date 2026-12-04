import sqlite3
from datetime import datetime, timezone
import joblib
import numpy as np

DB_PATH = "iris.db"
MODEL_PATH = "model.joblib"
CLASS_NAMES = ["setosa", "versicolor", "virginica"]


def run_batch_prediction():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT i.id, i.sepal_length, i.sepal_width, i.petal_length, i.petal_width
        FROM input_data i
        LEFT JOIN predictions p ON i.id = p.id
        WHERE p.id IS NULL
    """)
    rows = cursor.fetchall()

    if not rows:
        print("Нет новых записей для предсказания.")
        conn.close()
        return

    ids = [row[0] for row in rows]
    features = np.array([row[1:] for row in rows], dtype=float)

    model = joblib.load(MODEL_PATH)
    preds = model.predict(features)

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    results = []
    for row_id, pred in zip(ids, preds):
        pred_idx = int(pred)
        class_label = CLASS_NAMES[pred_idx] if 0 <= pred_idx < len(CLASS_NAMES) else str(pred_idx)
        results.append((row_id, class_label, timestamp))

    cursor.executemany(
        """
        INSERT INTO predictions (id, prediction, prediction_timestamp)
        VALUES (?, ?, ?)
        """,
        results,
    )

    conn.commit()
    conn.close()
    print(f"Обработано записей: {len(results)}. Результаты сохранены в predictions.")


if __name__ == "__main__":
    run_batch_prediction()