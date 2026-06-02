import uuid

from resources.services.employer_employee_service import service as EmployerEmployeeService
from libraries.execution_exception import ExecutionException
from typing import List, Dict, Optional
import copy

import logging
logger = logging.getLogger(__name__)

class TakenVacation:
    template = {
    "period": {
        "startDate": "",
        "endDate": ""
    },
    "employmentFraction": {
        "numerator": 0,
        "denominator": 0
    },
    "takenVacationHours": 0
    }
    def __init__(
        self,
        start_date: str,
        end_date: str,
        employment_fraction_numerator: int,
        employment_fraction_denominator: int,
        taken_vacation_hours: int
    ):
        self.start_date = start_date
        self.end_date = end_date
        self.employment_fraction_numerator = employment_fraction_numerator
        self.employment_fraction_denominator = employment_fraction_denominator
        self.taken_vacation_hours = taken_vacation_hours

    def to_dict(self) -> Dict:
        """Convert the TakenVacation instance to a dictionary."""
        taken_vacation_dict = copy.deepcopy(self.template)
        taken_vacation_dict["period"]["startDate"] = self.start_date
        taken_vacation_dict["period"]["endDate"] = self.end_date
        taken_vacation_dict["employmentFraction"]["numerator"] = self.employment_fraction_numerator
        taken_vacation_dict["employmentFraction"]["denominator"] = self.employment_fraction_denominator
        taken_vacation_dict["takenVacationHours"] = self.taken_vacation_hours
        return taken_vacation_dict

class VacationCertificateBuilder:
    """Builder for vacation certificate related API calls."""
    certificate_body_template = {
        "period": {
            "startDate": "",
            "endDate": ""
        },
        "employments": [
            {
                "period": {
                    "startDate": "",
                    "endDate": ""
                },
                "employmentFraction": {
                    "numerator": 0,
                    "denominator": 0
                },
                "nonAssimilatedHours": 0,
                "youthAndSeniorVacationHours": 0
            }
        ],
        "takenVacations": [],
        "calculationDate": "",
        "essReference": ""
    }

    blueCollarInformation = {
            "totalGrossVacationPay": 0,
            "grossYearWage108Percent": 0
        }

    whiteCollarInformation = {
            "singleVacationPay": 0,
            "doubleVacationPay": 0,
            "supplementaryDoubleVacationPay": 0,
            "interim": True
        }

    def __init__(
        self,
        client,
        validate_responses: bool = True,
    ):
        self.client = client
        self.validate_responses = validate_responses
        self.service = EmployerEmployeeService

    def _is_valid_uuid(self, gui_id: str) -> bool:
        try:
            uuid.UUID(gui_id)
            return True
        except ValueError:
            return False

    async def _check_certificate_exists(self, vacation_ess_ref: str) -> bool:
        """Check if a vacation certificate already exists for the given agreement."""
        response = await self.service.test_support.vacation_certificates.by_ess_reference.get(self.client, vacation_ess_ref)
        if response.status == 200 and response.body:
            return True
        return False

    async def sync_certificate(self):
        """Sync the vacation certificate data."""
        response = await self.service.v1.synchronize.vacation_certificates.post(self.client)
        if self.validate_responses and response.status != 202:
            logger.error(f"Failed to synchronize vacation certificates. Status: {response.status}, Body: {response.body}")
            raise ExecutionException("Failed to synchronize vacation certificates")

    async def build(
        self,
        vacation_ess_ref: str,
        start_date: str,
        end_date: str,
        employee_ref: str,
        employment_fraction_numerator: int,
        employment_fraction_denominator: int,
        nonAssimilatedHours: int = 0,
        youthAndSeniorVacationHours: int = 0,
        is_blue_collar: bool = False,
        blue_collar_information: Dict = None,
        whiteCollarInformation: Dict = None,
        taken_vacations: List[TakenVacation] = None
    ) -> Dict:
        """Build the vacation certificate body."""
        certificate_body = copy.deepcopy(self.certificate_body_template)
        certificate_body["essReference"] = vacation_ess_ref

        certificate_body["period"]["startDate"] = start_date
        certificate_body["period"]["endDate"] = end_date
        certificate_body["employments"][0]["period"]["startDate"] = start_date
        certificate_body["employments"][0]["period"]["endDate"] = end_date
        certificate_body["employments"][0]["employmentFraction"]["numerator"] = employment_fraction_numerator
        certificate_body["employments"][0]["employmentFraction"]["denominator"] = employment_fraction_denominator
        if taken_vacations:
            certificate_body["takenVacations"] = [tv.to_dict() for tv in taken_vacations]

        if is_blue_collar:
            certificate_body["blueCollarInformation"] = copy.deepcopy(self.blueCollarInformation)
            if blue_collar_information:
                certificate_body["blueCollarInformation"].update(blue_collar_information)
        else:
            certificate_body["whiteCollarInformation"] = copy.deepcopy(self.whiteCollarInformation)
            if whiteCollarInformation:
                certificate_body["whiteCollarInformation"].update(whiteCollarInformation)

        if nonAssimilatedHours >0:
            certificate_body["employments"][0]["nonAssimilatedHours"] = nonAssimilatedHours

        if youthAndSeniorVacationHours >0:
            certificate_body["employments"][0]["youthAndSeniorVacationHours"] = youthAndSeniorVacationHours

        logger.info(f"Built vacation certificate body: {certificate_body} for person with reference: {employee_ref}")
        if not self._is_valid_uuid(employee_ref):
            raise ValueError("Only persons GUIDs are supported for this function")

        response = await self.service.v2.persons.by_id.vacation_certificates.post(self.client, employee_ref, certificate_body)
        if self.validate_responses and response.status != 201:
            logger.error(f"Failed to create vacation certificate. Status: {response.status}, Body: {response.body}")
            raise ExecutionException(f"Failed to create vacation certificate with body: {certificate_body}")

        #await self.sync_certificate()
        return response.body
