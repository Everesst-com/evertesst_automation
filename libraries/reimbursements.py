from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.wage_codes import Reimbursements
from libraries.execution_exception import ExecutionException
import uuid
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

    async def set_reimbursement_for_occasional_employee_agreements(
        self,
        agreement_id:str,
        start_date:str,
        end_date:str | None,
        amount:int, code:Reimbursements
    ) -> dict:
        """
        Sets reimbursement for occasional employee agreements.
        :param occasional_employee_agreement_id: The ID of the occasional employee agreement. (EssRef or Guid)
        :type occasional_employee_agreement_id: str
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
        logger.info(f"Setting reimbursement for occasional employee agreement {agreement_id} with body: {body}")
        if not self._is_valid_uuid(agreement_id):
            response = await self.service.v1.occasional_employee_agreements.by_ess_reference.reimbursements.put(self.client, agreement_id,body)

        response = await self.service.v2.occasional_employee_agreements.by_id.reimbursements.put(self.client, agreement_id,body)

        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to add involuntary part times. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    async def set_managing_director_agreements_reimbursement(self,
        agreement_id:str,
        start_date:str,
        end_date:str | None,
        amount:int | None,
        code:Reimbursements
    ) -> dict:
        """
        Creates or updates reimbursements for managing director agreements.
        :param agreement_id: The ID of the agreement. (EssRef or Guid)
        :type agreement_id: str
        :param start_date: The start date of the reimbursement period.
        :type start_date: str
        :param end_date: The end date of the reimbursement period.
        :type end_date: str | None
        :param amount: The amount to be reimbursed.
        :type amount: int | None
        :param code: The reimbursement code.
        :type code: Reimbursements
        :return: The response from the reimbursement service.
        :rtype: dict
        """
        body = [{
            "period" :{
                "startDate": start_date,
                "endDate": end_date if end_date else ""
            },
            "reimbursements": [
                {
                    "amount": amount if amount else 0,
                    "definition": str(code)
                }
            ]
        }]
        logger.info(f"Setting reimbursement for managing director agreement {agreement_id} with body: {body}")
        if not self._is_valid_uuid(agreement_id):
            response = await self.service.v1.managing_director_agreements.by_ess_reference.reimbursements.put(self.client, agreement_id,body)

        response = await self.service.v2.managing_director_agreements.by_id.reimbursements.put(self.client, agreement_id,body)

        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to add involuntary part times. Status: {response.status}, Body: {response.body}")
        
        return {"status": response.status, "body": response.body}

    async def set_structural_employee_agreements_reimbursement(
        self, agreement_id:str,
        start_date:str,
        end_date:str | None,
        amount:int | None, code:Reimbursements
    ) -> dict:
        """
        Configures reimbursements for structural employee agreements.
        :param agreement_id: The ID of the agreement. (EssRef or Guid)
        :type agreement_id: str
        :param start_date: The start date of the reimbursement period.
        :type start_date: str
        :param end_date: The end date of the reimbursement period.
        :type end_date: str | None
        :param amount: The amount to be reimbursed.
        :type amount: int | None
        :param code: The reimbursement code.
        :type code: Reimbursements
        :return: Description
        :rtype: dict
        """
        body = [{
            "period" :{
                "startDate": start_date,
                "endDate": end_date if end_date else ""
            },
            "reimbursements": [
                {
                    "amount": amount if amount else 0,
                    "definition": str(code)
                }
            ]
        }]
        logger.info(f"Setting reimbursement for structural employee agreement {agreement_id} with body: {body}")
        if not self._is_valid_uuid(agreement_id):
            response = await self.service.v1.structural_employee_agreements.by_ess_reference.reimbursements.put(self.client, agreement_id,body)

        response = await self.service.v2.structural_employee_agreements.by_id.reimbursements.put(self.client, agreement_id,body)
        
        if self.validate_responses and response.status not in [200, 204]:
            raise Exception(f"Failed to add involuntary part times. Status: {response.status}, Body: {response.body}")
        
        return {"status": response.status, "body": response.body}

    async def get_structural_employee_agreements_reimbursement(self, agreement_id:str) -> dict:
        """
        Gets the reimbursements for structural employee agreements.
        
        :param self: Description
        :param agreement_id: Description
        :type agreement_id: str
        :return: The response from the reimbursement service.
        :rtype: dict
        """
        response = await self.service.test_support.structural_employee_agreements.by_ess_reference.reimbursements.get(self.client, agreement_id)

        if self.validate_responses and response.status != 200:
            raise Exception(f"Failed to get reimbursements. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    async def get_managing_director_agreements_reimbursement(self, agreement_id:str) -> dict:
        """
        Gets the reimbursements for managing director agreements.
        
        :param agreement_id: The ID of the agreement. (EssRef or Guid)
        :type agreement_id: str
        :return: The response from the reimbursement service.
        :rtype: dict"
        """
        response = await self.service.test_support.managing_director_agreements.by_ess_reference.reimbursements.get(self.client, agreement_id)

        if self.validate_responses and response.status != 200:
            raise Exception(f"Failed to get reimbursements. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    async def get_occasional_employee_agreements_reimbursement(self, agreement_id:str) -> dict:
        """
        Gets the reimbursements for occasional employee agreements.
        
        :param agreement_id: The ID of the occasional employee agreement. (EssRef or Guid)
        :type agreement_id: str
        :return: The response from the reimbursement service.
        :rtype: dict
        """
        response = await self.service.test_support.occasional_employee_agreements.by_ess_reference.reimbursements.get(self.client, agreement_id)

        if self.validate_responses and response.status != 200:
            raise Exception(f"Failed to get reimbursements. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    def _is_valid_uuid(self, gui_id: str) -> bool:
        try:
            uuid.UUID(gui_id)
            return True
        except ValueError:
            return False
