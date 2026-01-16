from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.wage_codes import Reimbursements
import uuid

class RegisterReimbursementsBuilder:
    
    def __init__(
        self, 
        client,
        service: EmployerEmployeeService,
        validate_responses: bool = True,
    ):
        self.client = client
        self.service = service
        self.validate_responses = validate_responses

    async def set_reimbursement_for_occasional_employee_agreements(self, 
            occasional_employee_agreement_id:str, 
            start_date:str,
            end_date:str | None,
            amount:int, code:Reimbursements) -> dict:
        body = [{
            'period:' :{
                'startDate': start_date,
                'endDate': end_date
            },
            'reimbursements': [
                {
                    'amount': amount,
                    'code': code.value
                }
            ]
        }]
        
        if not self._is_valid_uuid(occasional_employee_agreement_id):
            response = await self.service.v1.occasional_employee_agreements.reimbursements.put(self.client, occasional_employee_agreement_id,body)
        else:
            response = await self.service.v2.occasional_employee_agreements.reimbursements.put(self.client, occasional_employee_agreement_id,body)
        
        if self.validate_responses and response.status not in [200, 204]:
            raise Exception(f"Failed to add involuntary part times. Status: {response.status}, Body: {response.body}")
        
        return {"status": response.status, "body": response.body}

    def _is_valid_uuid(self, id: str) -> bool:
        try:
            uuid.UUID(id)
            return True
        except ValueError:
            return False