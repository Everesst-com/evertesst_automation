import logging
from datetime import datetime, timezone
import numpy as np
import pandas as pd

from dateutil.relativedelta import relativedelta
logger = logging.getLogger(__name__)


def get_date(year: int = None, month: int = None, day: int = None,
        years: int = None, months: int = None, days: int = None):
    """
    Helper to create date objects.
    
    Args:
        year: Absolute year value
        month: Absolute month value
        day: Absolute day value
        years: Relative years offset
        months: Relative months offset
        days: Relative days offset
    """
    now = datetime.now(timezone.utc)

    delta_kwargs = {}
    if year is not None:
        delta_kwargs['year'] = year
    if month is not None:
        delta_kwargs['month'] = month
    if day is not None:
        delta_kwargs['day'] = day
    if years is not None:
        delta_kwargs['years'] = years
    if months is not None:
        delta_kwargs['months'] = months
    if days is not None:
        delta_kwargs['days'] = days

    delta = relativedelta(**delta_kwargs)
    new_date = now + delta
    formatted_date = new_date.strftime("%Y-%m-%d")
    return formatted_date

def get_now():
    """Get current datetime in UTC."""
    return datetime.now(timezone.utc)

def get_workdays(start_date: str, end_date: str) -> int:
    """Calculate the number of business days between two dates.
    
    Args:
        start_date: Start date in 'YYYY-MM-DD' format
        end_date: End date in 'YYYY-MM-DD' format
    
    Returns:
        Number of business days between start_date and end_date
    """
    return np.busday_count(start_date, end_date)

def get_workdays_including_last_day(start_date: str, end_date: str) -> int:
    """
    Calculate the number of business days between two dates, including
    the last day and excluding the specified annual holidays.
    """
    weekmask = "Mon Tue Wed Thu Fri"
    holiday_month_days = ((1, 1), (12, 25), (5, 1), (11, 11), (7, 21), (11, 1))
    start_year = pd.Timestamp(start_date).year
    end_year = pd.Timestamp(end_date).year
    holidays = [
        f"{year:04d}-{month:02d}-{day:02d}"
        for year in range(min(start_year, end_year), max(start_year, end_year) + 1)
        for month, day in holiday_month_days
    ]
    business_day = pd.offsets.CustomBusinessDay(weekmask=weekmask, holidays=holidays)
    days = pd.date_range(start_date, end_date, freq=business_day)
    return len(days)

def get_weekdays(start_date: str, end_date: str, day: str) -> int:
    """Calculate the number of specific weekdays between two dates.

    Args:
        start_date: Start date in 'YYYY-MM-DD' format
        end_date: End date in 'YYYY-MM-DD' format
        day: The day of the week to count (e.g., 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    Returns:
        Number of occurrences of the specified weekday between start_date and end_date
    """
    day_mapping = {
        'Mon': 0, 'Tue': 1, 'Wed': 2, 'Thu': 3, 
        'Fri': 4, 'Sat': 5, 'Sun': 6
    }

    target_day = day_mapping.get(day)
    if target_day is None:
        raise ValueError(f"Invalid day: {day}. Must be one of {list(day_mapping.keys())}")

    total_days = np.arange(np.datetime64(start_date), np.datetime64(end_date))
    weekdays = np.array([d.astype('datetime64[D]').item().weekday() for d in total_days])
    return np.sum(weekdays == target_day)

def convert_to_datetime(date_str: str) -> datetime:
    """Convert ISO 8601 date string to datetime object in UTC.
    
    Args:
        date_str: Date string in ISO 8601 format

    Returns:
        Datetime object in UTC
    """
    return datetime.fromisoformat(date_str.replace("Z", "+00:00"))

def convert_to_iso_format(date_str: str) -> str:
    """Convert a date string to ISO 8601 format in UTC.
    
    Args:
        date_str: Date string in 'YYYY-MM-DD' format
    Returns:
        Date string in ISO 8601 format (e.g., '2024-01-01T00:00:00.000Z')
    """
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    utc_date = date_obj.replace(tzinfo=timezone.utc)
    return utc_date.strftime("%Y-%m-%dT%H:%M:%S.%fZ")[:-4] + "Z"

def get_end_of_month(date_str: str) -> str:
    """Get the last day of the month for a given date."""
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    # Calculate the first day of the next month
    if date_obj.month == 12:
        next_month = date_obj.replace(year=date_obj.year + 1, month=1, day=1)
    else:
        next_month = date_obj.replace(month=date_obj.month + 1, day=1)
    # Subtract one day to get the last day of the current month
    end_of_month = next_month - relativedelta(days=1)
    return end_of_month.strftime("%Y-%m-%d")

def subtract_days(date_str: str, days: int) -> str:
    """Subtract a number of days from a given date."""
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    new_date = date_obj - relativedelta(days=days)
    return new_date.strftime("%Y-%m-%d")

def get_performance_period() -> tuple[str, str, str, str]:
    """
    Returns the most recent full calendar month (start_date, end_date) that satisfies:
    - start_date is not more than 6 months in the past
    - duration is at least 30 days

    Returns:
        Tuple of (start_date, end_date, next_month_end, start_agreement) as 'YYYY-MM-DD' strings
    
    Raises:
        ValueError: If no valid month is found within the 6-month window
    """
    today = datetime.now(timezone.utc)
    earliest_allowed = today - relativedelta(months=6)

    for months_back in range(1, 7):
        candidate = today - relativedelta(months=months_back)
        start = candidate.replace(day=1)
        end = start + relativedelta(months=1) - relativedelta(days=1)
        next_month_end = end + relativedelta(months=1)
        start_agreement = start - relativedelta(months=1)

        if start < earliest_allowed:
            break

        duration = (end - start).days + 1  # inclusive
        if duration >= 31:
            return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"), next_month_end.strftime("%Y-%m-%d"), start_agreement.strftime("%Y-%m-%d")

    raise ValueError("No valid performance period found within the 6-month window")

def get_workdays_in_period(
    start_date: str,
    end_date: str,
    hours_per_day: int = 8
) -> dict:
    """
    This function calculates the number of work days and work hours 
    in a given period, as well as the worked hours after subtracting 40 hours.
    
    :param start_date: Description
    :type start_date: str
    :param end_date: Description
    :type end_date: str
    :param hours_per_day: The number of hours worked per day
    :type hours_per_day: int
    :return: Description
    :rtype: dict
    """
    logger.info(f"Calculating workdays in period from {start_date} to {end_date}")
    work_days = get_workdays(start_date=start_date, end_date=end_date)
    logger.info(f"Number of work days: {work_days}")
    work_hours = work_days * hours_per_day
    worked_hours = work_hours - 40
    return {
        "work_days": work_days,
        "work_hours": work_hours,
        "worked_hours": worked_hours
    }

def get_weekdays_in_period(start_date: str,
    end_date: str,
    hours_per_day: int,
    excluded_days: list[str] = None,
) -> dict:
    """
    Calculate the number of week days and work hours in a period, excluding specified days.
    
    :param start_date: the start date of the period
    :type start_date: str
    :param end_date: The end date of the period
    :type end_date: str
    :param excluded_days: The list of days to exclude (e.g., ["Mon", "Fri"])
    :type excluded_days: list[str]
    :param hours_per_day: The number of hours worked per day
    :type hours_per_day: int
    :rtype: dict
    """
    logger.info(f"Calculating workdays in period from {start_date} to {end_date}")
    #all_workdays = get_workdays(start_date=start_date, end_date=end_date)
    all_workdays = get_workdays_including_last_day(start_date=start_date, end_date=end_date)
    logger.info(f"Number of work days: {all_workdays}")
    workdays = all_workdays
    for day in excluded_days:
        excluded_day = get_weekdays(start_date=start_date, end_date=end_date, day=day)
        logger.info(f"Excluding for {day}, number:{excluded_day} from total workdays")
        workdays = workdays - excluded_day
    logger.info(f"Total workdays between {start_date} and {end_date}: {workdays}")
    #mondays = get_weekdays(start_date=start_date, end_date=end_date, day="Mon")
    #fridays = get_weekdays(start_date=start_date, end_date=end_date, day="Fri")
    #workdays = all_workdays - mondays - fridays
    work_hours = workdays * hours_per_day
    return {
        "work_days": workdays,
        "work_hours": work_hours
    }

def determine_quarter(date_str: str) -> str:
    """Determine the quarter for a given date string."""
    month = int(date_str[5:7])
    year = date_str[:4]
    quarter = (month - 1) // 3 + 1
    return f"{year}{quarter}"