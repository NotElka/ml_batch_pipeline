import time
import schedule
from batch_predict import run_batch_prediction
from init_db import init_db


def job():
    print("Запуск пакетного предсказания...")
    run_batch_prediction()


def start_scheduler(interval_minutes=5):
    init_db()
    job()

    schedule.every(interval_minutes).minutes.do(job)
    print(f"Планировщик запущен. Интервал: каждые {interval_minutes} мин.")

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    start_scheduler(interval_minutes=1)