from enum import Enum

class Reimbursements(Enum):
    CONTRIBUTION_SOCIAL_FUND_REIMBURSEMENT = 510
    TRADE_UNION_MEMBERSHIP_FEES_REIMBURSEMENT = 511
    WITHHOLDING_PERSONNEL_UNION_REIMBURSEMENT = 516
    BAIL_REIMBURSEMENT = 519
    GUARANTEE_REIMBURSEMENT = 520
    DEDUCTION_WORK_CLOTHES_REIMBURSEMENT = 523
    PERSONAL_CONTRIBUTION_FOR_SUPPLEMENTARY_PENSION_REIMBURSEMENT = 567
    DEBT_REIMBURSEMENT = 595
    PERSONAL_CONTRIBUTION_HOSPITAL_INSURANCE_FAMILY_REIMBURSEMENT = 5099

    def __str__(self) -> str:
        return str(self.name)

class PerformanceCode():
    """
    Class to manage performance codes and their corresponding values.
    """
    codes= {
        "ADDITIONAL_HOURS_PARTTIME_WORK": 1917,
        "ILLNESS": 50,
        "MATERNITY_LEAVE": 359,
        "PRIVATE_ACCIDENT": 55,
        "UNEMPLOYMENT_FORCE_MAJEURE": 471,
        "UNEMPLOYMENT_ECONOMIC_REASONS": 371,
        "YOUTH_OR_SENIOR_VACATION": 462,
        "ILLNESS_UNPAID_TEMPORARY_UNEMPLOYMENT": 3532
    }
    def __init__(self):
        pass

    def get_performance_code_by_value(self, value: str):
        """
        Get the performance code and return its value.
        """
        for name, code in self.codes.items():
            if name == value:
                return str(code).zfill(4)
        raise ValueError(f"Performance code with value '{value}' not found.")
