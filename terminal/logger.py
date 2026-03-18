from datetime import datetime
import os

# Dit is enkel voor history.log kan zijn dat dit nog verwijderd wordt

LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "history.log")


def init(env: str):
    global LOG_PATH
    LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", env, "history.log")


def _log(message: str):
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_PATH, "a") as f:
        f.write(f"{timestamp}: {message}\n")

def log_company_created(company_name: str):
    _log(f"Company '{company_name}' aangemaakt")

def log_employee_created(employee_ess_reference: str):
    _log(f"Persoon '{employee_ess_reference}' aangemaakt")

def log_agreement_created(ess_reference: str, agreement_type: str):
    _log(f"Agreement '{ess_reference}' ({agreement_type}) aangemaakt")

def log_performance_added(agreement_ess_reference: str, code: str, start_date: str, end_date: str):
    _log(f"Performance toegevoegd aan agreement '{agreement_ess_reference}': {code} van {start_date} tot {end_date}")

def log_wage_elements_added(agreement_ess_reference: str, count: int):
    _log(f"{count} wage element(s) toegevoegd aan agreement '{agreement_ess_reference}'")

def log_wages_finalized(agreement_ess_reference: str, wage_period_end_date: str, agreement_type: str = "employee"):
    _log(f"Lonen gefinaliseerd ({agreement_type}) voor agreement '{agreement_ess_reference}' tot {wage_period_end_date}")

def log_company_car_created(car_ess_reference: str):
    _log(f"Company car '{car_ess_reference}' aangemaakt")

def log_company_car_assigned(car_ess_reference: str, agreement_ess_reference: str):
    _log(f"Company car '{car_ess_reference}' toegewezen aan agreement '{agreement_ess_reference}'")


