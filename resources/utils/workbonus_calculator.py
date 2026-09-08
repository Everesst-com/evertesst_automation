from typing import Literal
import logging
import random
logger = logging.getLogger(__name__)

# BLUE_COLLAR monthly-to-hourly conversion, based on a 40h/week reference
HOURS_PER_WEEK = 40
WEEKS_PER_YEAR = 52
MONTHS_PER_YEAR = 12
MONTHLY_HOURS = (HOURS_PER_WEEK * WEEKS_PER_YEAR) / MONTHS_PER_YEAR  # 173.33

def determine_quarter(date_str: str) -> str:
    """Determine the quarter for a given date string."""
    month = int(date_str[5:7])
    year = date_str[:4]
    quarter = (month - 1) // 3 + 1
    return f"{year}{quarter}"

class WorkBonusCalculator:
    """
    A class to calculate the work bonus based on the basic wage, calculation date, and type of employment.
    """
    def __init__(self,
        basic_wage:float,
        calculation_date:str,
        type_of_employment:Literal["WHITE_COLLAR", "BLUE_COLLAR"]
    ):
        """
        Initialize the WorkBonusCalculator with employee wage information.

        Args:
            basic_wage: The employee's basic wage in euros.
            calculation_date: ISO format date string (YYYY-MM-DD) for bonus calculation.
            type_of_employment: Employment classification, either "WHITE_COLLAR" or "BLUE_COLLAR".
        """
        self.basic_wage = basic_wage
        self.calculation_date = calculation_date
        self.type_of_employment = type_of_employment

    def _calculatePartA(self):
        """Calculate part A of the work bonus."""
        quarter = determine_quarter(self.calculation_date)
        thresholds = _get_wage_thresholds(quarter)
        lower = thresholds["part_a_lower"]
        upper = thresholds["part_a_upper"]
        if self.type_of_employment == "WHITE_COLLAR":
            amount = thresholds["part_a_white_collar_amount"]
            rate = thresholds["part_a_white_collar_rate"]
        else:
            amount = thresholds["part_a_blue_collar_amount"]
            rate = thresholds["part_a_blue_collar_rate"]

        result: float
        if self.basic_wage <= lower:
            logger.info("part A: lower basic wage")
            result = float(amount)
        elif self.basic_wage <= upper:
            logger.info("part A: middle basic wage")
            result = amount - (rate * (self.basic_wage - lower))
        else:
            logger.info("part A: basic wage is too high")
            result = float(0)
        logger.info(f"Calculated for quarter {quarter} part A: {result}")
        return result

    def _calculatePartB(self):
        """Calculate part B of the work bonus based on the basic wage and type of employment."""
        quarter = determine_quarter(self.calculation_date)
        thresholds = _get_wage_thresholds(quarter)
        lower = thresholds["part_b_lower"]
        upper = thresholds["part_b_upper"]
        if self.type_of_employment == "WHITE_COLLAR":
            amount = thresholds["part_b_white_collar_amount"]
            rate = thresholds["part_b_white_collar_rate"]
        else:
            amount = thresholds["part_b_blue_collar_amount"]
            rate = thresholds["part_b_blue_collar_rate"]

        result: float
        if self.basic_wage <= lower:
            logger.info("part B: lower basic wage")
            result = float(amount)
        elif self.basic_wage <= upper:
            logger.info("part B: middle basic wage")
            result = amount - (rate * (self.basic_wage - lower))
        else:
            logger.info("part B: basic wage is too high")
            result = float(0)
        logger.info(f"Calculated for quarter {quarter} part B: {result}")
        return result

    def calculate(self) -> float:
        """Calculate the total work bonus by summing part B and part A."""
        part_b = self._calculatePartB()
        part_a = self._calculatePartA()
        return round(part_b + part_a, 2)

def calculate_work_bonus_and_compare(
    basic_wage:float,
    calculation_date:str,
    type_of_employment:Literal["WHITE_COLLAR", "BLUE_COLLAR"],
    wageElements:list
) -> bool:
    """
    Calculate the work bonus and verify it against wage elements.

    Computes the total work bonus using basic wage, calculation date, and employment type,
    then compares it with the WORK_BONUS value in the provided wage elements list.

    Args:
        basic_wage: The employee's basic wage amount.
        calculation_date: ISO format date string (YYYY-MM-DD) for bonus calculation.
        type_of_employment: Employment classification type.
        wageElements: List of wage element dictionaries containing 'wageElementDefinitionId' and 'value'.

    Returns:
        True if calculated bonus matches the WORK_BONUS element value, False otherwise.
    """
    logger.info(f"Calculating work bonus for basic wage: {basic_wage} and employment type: {type_of_employment}")
    calculator = WorkBonusCalculator(basic_wage, calculation_date, type_of_employment)
    total = calculator.calculate()
    logger.info(f"Calculated work bonus: {total}")
    result:bool = False
    work_bonus:float
    social_contribution:float
    for element in wageElements:
        logger.info(f"Checking wage element: {element}")
        if element["wageElementDefinitionId"] == "WORK_BONUS":
            work_bonus = element["value"]
        if element["wageElementDefinitionId"] == "SOCIAL_CONTRIBUTION":
            social_contribution = element["value"]
    logger.info(f"Work bonus: {work_bonus}, Social contribution: {social_contribution}")

    if work_bonus == social_contribution:
        result = True
    elif total == work_bonus:
        result = True

    return result

def _get_wage_thresholds(quarter: str) -> dict:
    """
    Return the part A / part B basic-wage thresholds, flat amounts, and reduction rates
    for a given quarter.

    Mirrors the quarter match-case logic previously duplicated in _calculatePartA and
    _calculatePartB, so both the bonus calculation and give_basic_wage stay in sync.
    """
    match quarter:
        case "20261":
            return {
                "part_a_lower": 2833.36,
                "part_a_upper": 3271.48,
                "part_a_white_collar_amount": 123,
                "part_a_white_collar_rate": 0.2807,
                "part_a_blue_collar_amount": 132.84,
                "part_a_blue_collar_rate": 0.3032,
                "part_b_lower": 2218.73,
                "part_b_upper": 2833.36,
                "part_b_white_collar_amount": 165.87,
                "part_b_white_collar_rate": 0.2699,
                "part_b_blue_collar_amount": 179.14,
                "part_b_blue_collar_rate": 0.2915,
            }
        case "20262":
            return {
                "part_a_lower": 2550.50,
                "part_a_upper": 2880.32,
                "part_a_white_collar_amount": 168.62,
                "part_a_white_collar_rate": 0.2699,
                "part_a_blue_collar_amount": 182.11,
                "part_a_blue_collar_rate": 0.2915,
                "part_b_lower": 2880.32,
                "part_b_upper": 3336.98,
                "part_b_white_collar_amount": 125.04,
                "part_b_white_collar_rate": 0.2738,
                "part_b_blue_collar_amount": 135.04,
                "part_b_blue_collar_rate": 0.2957,
            }
        case "20263":
            return {
                "part_a_lower": 2937.93,
                "part_a_upper": 3336.98,
                "part_a_white_collar_amount": 127.54,
                "part_a_white_collar_rate": 0.3196,
                "part_a_blue_collar_amount": 137.74,
                "part_a_blue_collar_rate": 0.3452,
                "part_b_lower": 2300.62,
                "part_b_upper": 2937.93,
                "part_b_white_collar_amount": 171.99,
                "part_b_white_collar_rate": 0.2699,
                "part_b_blue_collar_amount": 185.75,
                "part_b_blue_collar_rate": 0.2915,
            }
        case "20264":
            return {
                "part_a_lower": 2937.93,
                "part_a_upper": 3336.98,
                "part_a_white_collar_amount": 127.54,
                "part_a_white_collar_rate": 0.3196,
                "part_a_blue_collar_amount": 137.74,
                "part_a_blue_collar_rate": 0.3452,
                "part_b_lower": 2300.62,
                "part_b_upper": 2937.93,
                "part_b_white_collar_amount": 171.99,
                "part_b_white_collar_rate": 0.2699,
                "part_b_blue_collar_amount": 185.75,
                "part_b_blue_collar_rate": 0.2915
            }
        case _:
            return {
                "part_a_lower": 2880.32,
                "part_a_upper": 3336.98,
                "part_a_white_collar_amount": 125.04,
                "part_a_white_collar_rate": 0.2738,
                "part_a_blue_collar_amount": 135.04,
                "part_a_blue_collar_rate": 0.2957,
                "part_b_lower": 2255.50,
                "part_b_upper": 2833.36,
                "part_b_white_collar_amount": 168.62,
                "part_b_white_collar_rate": 0.2699,
                "part_b_blue_collar_amount": 182.11,
                "part_b_blue_collar_rate": 0.2915,
            }


def give_basic_wage(
    quarter:str,
    type_of_employment:Literal["WHITE_COLLAR", "BLUE_COLLAR"],
    type_of_calculation:Literal["PART_A_LOWER","PART_A_MIDDLE","PART_B_LOWER","PART_B_MIDDLE","TO_HIGH","TO_LOW"]
)-> float:
    """
    Return a basic wage matching the requested bracket for the given quarter.

    The returned value sits in the monthly-wage bracket implied by type_of_calculation,
    using the same per-quarter thresholds as _calculatePartA / _calculatePartB.
    For BLUE_COLLAR, the monthly value is converted to an hourly wage using MONTHLY_HOURS.
    """
    thresholds = _get_wage_thresholds(quarter)
    monthly_wage: float = 0.0

    match type_of_calculation:
        case "TO_HIGH":
            monthly_wage = thresholds["part_a_upper"] + 100
        case "TO_LOW":
            monthly_wage = float(1000)
        case "PART_A_LOWER":
            monthly_wage = thresholds["part_a_lower"]
        case "PART_A_MIDDLE":
            monthly_wage = round(
                random.uniform(thresholds["part_a_lower"], thresholds["part_a_upper"]), 2
            )
        case "PART_B_LOWER":
            monthly_wage = thresholds["part_b_lower"]-float(0.5)
        case "PART_B_MIDDLE":
            monthly_wage = round(
                random.uniform(thresholds["part_b_lower"], thresholds["part_b_upper"]), 2
            )

    if type_of_employment == "BLUE_COLLAR":
        return round(monthly_wage / MONTHLY_HOURS, 2)

    return monthly_wage
