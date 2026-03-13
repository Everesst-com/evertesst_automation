from datetime import datetime


def parse_date(value: str) -> str:
    """Zet DD-MM-YYYY of DD/MM/YYYY om naar YYYY-MM-DD. Accepteert ook YYYY-MM-DD direct."""
    for fmt in ("%d-%m-%Y", "%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    raise ValueError(f"Ongeldige datumnotatie: '{value}'. Gebruik DD-MM-YYYY.")