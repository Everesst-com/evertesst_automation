from datetime import datetime
from typing import Any, Dict, List


def calculate_global_period(items: List[Dict[str, Any]]) -> Dict[str, str]:
    """Calculate the global period from a list of items with period fields.
    
    Args:
        items: List of dictionaries containing 'period' with 'startDate' and 'endDate'
        
    Returns:
        Dictionary with 'startDate' and 'endDate' representing the min/max range
        If any item has an empty end_date, the global end_date will be empty
    """
    all_dates = []
    has_empty_end_date = False
    
    for item in items:
        start_date = item["period"].get("startDate", "")
        end_date = item["period"].get("endDate", "")
        
        if start_date:
            all_dates.append(datetime.fromisoformat(start_date))
        if end_date:
            all_dates.append(datetime.fromisoformat(end_date))
        else:
            has_empty_end_date = True

    if not all_dates:
        return {"startDate": "", "endDate": ""}

    min_date = min(all_dates)
    
    # If any period has an empty end_date, use empty string for max
    if has_empty_end_date:
        max_date_str = ""
    else:
        max_date = max(all_dates)
        max_date_str = max_date.strftime("%Y-%m-%d")

    return {
        "startDate": min_date.strftime("%Y-%m-%d"),
        "endDate": max_date_str,
    }
