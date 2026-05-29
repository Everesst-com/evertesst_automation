from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.wage_codes import Reimbursements
import logging

logger = logging.getLogger(__name__)

class RegisterReimbursementsBuilder:
    """Builder class for managing reimbursements in employer-employee agreements."""
    def __init__(
        self,
        client,
        validate_responses: bool = True,
    ):
        self.client = client
        self.service = EmployerEmployeeService
        self.validate_responses = validate_responses

    async def set_reimbursement_for_agreement(
        self,
        setup: dict,
        start_date:str,
        end_date:str | None,
        amount:int,
        code:Reimbursements
    ) -> dict:
        """
        Sets reimbursement for a given agreement.
        :param setup: The setup dictionary containing agreement details.
        :type setup: dict
        :param start_date: The start date of the reimbursement period.
        :type start_date: str
        :param end_date: The end date of the reimbursement period.
        :type end_date: str | None
        :param amount: The amount to be reimbursed.
        :type amount: int
        :param code: The reimbursement code.
        :type code: Reimbursements
        :return: The response from the reimbursement service.
        :rtype: dict
        """
        from resources.test_helpers import put_agreement_data
        body = [{
            "period" :{
                "startDate": start_date,
                "endDate": end_date if end_date else ""
            },
            "reimbursements": [
                {
                    "amount": amount,
                    "definition": str(code)
                }
            ]
        }]
        response = await put_agreement_data(self.client, setup, "reimbursements", body)
        return {"status": response.status, "body": response.body}
