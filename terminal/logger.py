from datetime import datetime
import os

LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "history.log")

def log_company_created(company_name: str):
    path = os.path.abspath("history.log")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "a") as f:
        f.write(f"{timestamp}: Company {company_name} Made\n")
