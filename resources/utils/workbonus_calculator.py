from typing import Literal
import logging
logger = logging.getLogger(__name__)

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

    def determine_quarter(self, date_str: str) -> str:
        """Determine the quarter for a given date string."""
        month = int(date_str[5:7])
        year = date_str[:4]
        quarter = (month - 1) // 3 + 1
        return f"{year}{quarter}"

    def _calculatePartA(self):
        """Calculate part A of the work bonus."""
        quarter = self.determine_quarter(self.calculation_date)
        result:float
        match quarter:
            case "20261":
                if self.basic_wage <= float(2833.36):
                    logger.info("part A: lower basic wage")
                    if self.type_of_employment == "WHITE_COLLAR":
                        result = float(123)
                    elif self.type_of_employment == "BLUE_COLLAR":
                        result = float(132.84)
                elif self.basic_wage > float(2833.36) and self.basic_wage <= float(3271.48):
                    logger.info("part A: middle basic wage")
                    if self.type_of_employment == "WHITE_COLLAR":
                        result = 123 - (0.2807 * (self.basic_wage - 2833.36))
                    if self.type_of_employment == "BLUE_COLLAR":
                        result = 132.84 - (0.3032 * (self.basic_wage - 2833.36))
                else:
                    logger.info("part A: basic wage is too high")
                    result = float(0)
            case _:
                if self.basic_wage <= float(2880.32):
                    logger.info("part A: lower basic wage")
                    if self.type_of_employment == "WHITE_COLLAR":
                        result = float(125.04)
                    elif self.type_of_employment == "BLUE_COLLAR":
                        result = float(135.04)
                elif self.basic_wage > float(2880.32) and self.basic_wage <= float(3336.98):
                    logger.info("part A: middle basic wage")
                    if self.type_of_employment == "WHITE_COLLAR":
                        result = 125.04 - (0.2738 * (self.basic_wage - 2880.32))
                    if self.type_of_employment == "BLUE_COLLAR":
                        result = 135.04 - (0.2957 * (self.basic_wage - 2880.32))
                else:
                    logger.info("part A: basic wage is too high")
                    result = float(0)
        logger.info(f"Calculated for quarter {quarter} part A: {result}")
        return result

    def _calculatePartB(self):
        """Calculate part B of the work bonus based on the basic wage and type of employment."""
        quarter = self.determine_quarter(self.calculation_date)
        result:float
        match quarter:
            case "20261":
                if self.basic_wage <= float(2218.73):
                    logger.info("part B: lower basic wage")
                    if self.type_of_employment == "WHITE_COLLAR":
                        result = float(165.87)
                    elif self.type_of_employment == "BLUE_COLLAR":
                        result = float(179.14)
                elif self.basic_wage > float(2218.73) and self.basic_wage <= float(2833.36):
                    logger.info("part B: middle basic wage")
                    if self.type_of_employment == "WHITE_COLLAR":
                        result = 165.87 - (0.2699 * (self.basic_wage - 2218.73))
                    elif self.type_of_employment == "BLUE_COLLAR":
                        result = 179.14 - (0.2915 * (self.basic_wage - 2218.73))
                else:
                    logger.info("part B: basic wage is too high")
                    result = float(0)
            case _:
                if self.basic_wage <= float(2255.50):
                    logger.info("part B: lower basic wage")
                    if self.type_of_employment == "WHITE_COLLAR":
                        result = float(168.62)
                    elif self.type_of_employment == "BLUE_COLLAR":
                        result = float(182.11)
                elif self.basic_wage > float(2255.80) and self.basic_wage <= float(2833.36):
                    logger.info("part B: middle basic wage")
                    if self.type_of_employment == "WHITE_COLLAR":
                        result = 168.62 - (0.2699 * (self.basic_wage - 2255.50))
                    elif self.type_of_employment == "BLUE_COLLAR":
                        result = 182.11 - (0.2915 * (self.basic_wage - 2255.50))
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