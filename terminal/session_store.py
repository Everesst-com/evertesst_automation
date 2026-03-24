import json
import os
from datetime import datetime

#Door de data op te slaan in een .json kunnen we meer doen dan history.log ons toelaat

STORE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "session_store.json")


def init(env: str):
    global STORE_PATH
    STORE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", env, "session_store.json")


def _load() -> dict:
    os.makedirs(os.path.dirname(STORE_PATH), exist_ok=True)
    if not os.path.exists(STORE_PATH):
        return {"companies": [], "employees": [], "agreements": [], "company_cars": []}
    defaults = {"companies": [], "employees": [], "agreements": [], "company_cars": []}
    try:
        with open(STORE_PATH, "r") as f:
            data = json.load(f)
        return {**defaults, **data}
    except (json.JSONDecodeError, KeyError):
        return defaults


def _save(data: dict):
    os.makedirs(os.path.dirname(STORE_PATH), exist_ok=True)
    with open(STORE_PATH, "w") as f:
        json.dump(data, f, indent=2)


def add_company(ess_reference: str, company_id: str):
    data = _load()
    data["companies"].append({
        "ess_reference": ess_reference,
        "company_id": company_id,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    _save(data)


def add_employee(ess_reference: str, person_id: str, company_ess_reference: str):
    data = _load()
    data["employees"].append({
        "ess_reference": ess_reference,
        "person_id": person_id,
        "company": company_ess_reference,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    _save(data)


def add_agreement(ess_reference: str, agreement_id: str, agreement_type: str, company_ess_reference: str, person_ess_reference: str = ""):
    data = _load()
    data["agreements"].append({
        "ess_reference": ess_reference,
        "agreement_id": agreement_id,
        "type": agreement_type,
        "company": company_ess_reference,
        "person": person_ess_reference,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    _save(data)


def get_companies() -> list:
    return _load()["companies"]


def get_employees() -> list:
    return _load()["employees"]


def get_agreements() -> list:
    return _load()["agreements"]


def add_company_car(ess_reference: str, company_car_id: str, company_ess_reference: str):
    data = _load()
    data["company_cars"].append({
        "ess_reference": ess_reference,
        "company_car_id": company_car_id,
        "company": company_ess_reference,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    _save(data)


def get_company_cars() -> list:
    return _load()["company_cars"]