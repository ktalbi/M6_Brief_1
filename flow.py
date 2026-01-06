from prefect import flow, task
from prefect.logging import get_run_logger
import os
import random

os.environ.setdefault("PYTHONIOENCODING", "utf-8")
os.environ.setdefault("PREFECT_API_URL", "http://127.0.0.1:4200/api")


@flow(name="periodic-model-check-flow")
def periodic_check():
    print('periodic check')
    prediction = check_random()
    print(task)
    logger = get_run_logger()
    if prediction >= 0.5:
        logger.info("INFO level log message from a task. prediction is ok")
    else :
        logger.critical("CRITICAL level log message from a task. prediction  < 0.5")


@task(retries=2, retry_delay_seconds=1)
def check_random(): 
    x = random.uniform(0, 0.9)

    return(x)



if __name__ == "__main__":
    periodic_check.serve(
        name="every-30s",
        interval=30 
    )