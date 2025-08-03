import schedule
import time
from main import run_pipeline

def start_scheduler():
    schedule.every().day.at("10:00").do(run_pipeline)
    while True:
        schedule.run_pending()
        time.sleep(60)
