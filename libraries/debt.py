from typing import Literal
from resources.helpers import fake
from resources.services.employer_employee_service import service as EmployerEmployeeService
from libraries.execution_exception import ExecutionException
import json

import copy
import logging
logger = logging.getLogger(__name__)

class DebtBuilder:
    """
    Builder for creating a debt for a person in the ESS system.
    """

    collective_debt_template =  {
        "essReference": "",
        "paymentInformation": {
            "paymentType": "BANK_TRANSFER",
            "companyBankAccount": {
                "iban": "",
                "bic": ""
            },
            "personBankAccount": {
                "iban": "",
                "bic": ""
            }
        },
        "rank": 1
    }

    wage_confiscation_template_retaining= {
        "executiveState" : None,
        "retainingState" : { }
    }

    wage_confiscation_template_executive={
        "executiveState" : {
            "objected" : False,
            "significationDate" : ""
        },
        "retainingState" : None
    }

    amountToWithholdHistory_template = [{
        "period": {
            "startDate": "",
            "endDate": ""
        },
        "amount": 2500
    }]

    paymentInformation_template = {
        "creditor" : {
            "address" : None,
            "bankAccount" : {
                "bic" : "",
                "iban" : ""
            },
            "name" : ""
        },
        "payReference" : ""
    }

    debt_template = {
        "essReference": "",
        "startAmount": 0,
        "startDate": "",
        "mannerOfCalculation": {
            "@type": "string",
        },
        "juridicalProcedure": {
            "@type": "string",
            "paymentInformation": {}
        },
        "rank": 1
    }

    debt_body = {
        "essReference": "",
        "numberOfDependentChildren": [
            {
            "period": {
                "startDate": "",
                "endDate": ""
            },
            "value": 0
            }
        ],
        "debt": None,
        "collectiveDebtSettlement": None,
        "personEssReference": ""
    }

    def __init__(
        self,
        client,
        person_ess_reference: str,
        debt_ess_reference: str,
        validate_responses: bool = True
    ):
        """
        Initialize the DebtBuilder.
        :param client: The client to use for API calls.
        :param person_ess_reference: The ESS reference of the person for whom the debt will be created.
        :param debt_ess_reference: The ESS reference of the debt to be created.
        :param validate_responses: Whether to validate API responses.
        """
        self.client = client
        self.service = EmployerEmployeeService
        self.faker = fake
        self.person_ess_reference = person_ess_reference
        self.debt_ess_reference = debt_ess_reference
        self.validate_responses = validate_responses
        self.person_id = None

    async def _check_person_exists(self) -> bool:
        """Check if person exists."""
        try:
            response = await self.service.test_support.persons.by_ess_reference.get(
                self.client, self.person_ess_reference
            )
            logger.info(f"Person check response: Status: {response.status}, Body: {response.body}")
            self.person_id = response.body.get("personId") if response.body else None
            return response.body is not None and response.body != {}
        except Exception:
            logger.error(f"Error occurred while checking person existence: {Exception}")
            return False

    async def _check_debt_exists(self) -> bool:
        """Check if debt exists."""
        try:
            response = await self.service.test_support.debt_files.by_ess_reference.get(
                self.client, self.debt_ess_reference
            )
            logger.info(f"Debt check response: Status: {response.status}, Body: {response.body}")
            return response.body is not None and response.body != {}
        except Exception:
            return False

    async def create_debt(
        self,
        mannerOfCalculation: Literal[
            "mannerOfCalculationWithScales",
            "mannerOfCalculationWithFixedAmount",
            "mannerOfCalculationWithFullSubjectToDebt"
        ],
        juridicalProcedure:Literal[
            "wageConfiscation",
            "activeWageDelegation",
            "overdueWageDelegation",
            "authenticWageTransfer",
            "privateDeedWageTransfer"
        ],
        startDate: str,
        startAmount: int = 2500,
        numberOfDependentChildren: int = 0,
        significationDate:str|None = None,
        wageConfiscationState:Literal["retaining","executive"]|None = None,
        objected: bool = False,
        collective_debt: bool = False
    ):
        """
        Create a debt for the person.
        :param mannerOfCalculation: The manner of calculation for the debt.
        :param juridicalProcedure: The juridical procedure for the debt.
        :param startDate: The start date of the debt.
        :param startAmount: The start amount of the debt.
        :param numberOfDependentChildren: The number of dependent children for the debt.
        :param significationDate: The date of signification for the debt.
        :param wageConfiscationState: The state of wage confiscation for the debt.
        :param objected: Whether the debt is objected or not.
        :param collective_debt: Whether the debt is a collective debt settlement or not.
        """
        if await self._check_debt_exists():
            logger.info(f"Debt with ESS reference {self.debt_ess_reference} already exists. Skipping creation.")
            return {}
        if self.person_id is None:
            await self._check_person_exists()

        body = copy.deepcopy(self.debt_body)
        body["essReference"] = self.debt_ess_reference
        body["numberOfDependentChildren"][0]["value"] = numberOfDependentChildren
        body["numberOfDependentChildren"][0]["period"]["startDate"] = startDate
        body["personId"] = self.person_id
        if collective_debt:
            body["collectiveDebtSettlement"] = copy.deepcopy(self.collective_debt_template)
            body["collectiveDebtSettlement"]["essReference"] = self.debt_ess_reference+"-debt"
            body["collectiveDebtSettlement"]["paymentInformation"]["companyBankAccount"]["iban"] = self.faker.iban()
            body["collectiveDebtSettlement"]["paymentInformation"]["companyBankAccount"]["bic"] = self.faker.bic_code()
            body["collectiveDebtSettlement"]["paymentInformation"]["personBankAccount"]["iban"] = self.faker.iban()
            body["collectiveDebtSettlement"]["paymentInformation"]["personBankAccount"]["bic"] = self.faker.bic_code()
        else:
            body["debt"] = copy.deepcopy(self.debt_template)
            body["debt"]["essReference"] = self.debt_ess_reference+"-debt"
            body["debt"]["startAmount"] = startAmount
            body["debt"]["startDate"] = startDate
            body["debt"]["mannerOfCalculation"]["@type"] = mannerOfCalculation
            body["debt"]["juridicalProcedure"]["@type"] = juridicalProcedure
            match mannerOfCalculation:
                case "mannerOfCalculationWithScales":
                    body["debt"]["mannerOfCalculation"]["amountToWithholdHistory"] = None
                case "mannerOfCalculationWithFixedAmount":
                    body["debt"]["mannerOfCalculation"]["amountToWithholdHistory"] = copy.deepcopy(self.amountToWithholdHistory_template)
                    body["debt"]["mannerOfCalculation"]["amountToWithholdHistory"][0]["period"]["startDate"] = startDate
                    body["debt"]["mannerOfCalculation"]["amountToWithholdHistory"][0]["amount"] = startAmount
            
            if juridicalProcedure == "privateDeedWageTransfer":
                body["debt"]["juridicalProcedure"]["objected"] = objected
            
            if juridicalProcedure == "wageConfiscation" and wageConfiscationState == "retaining":
                body["debt"]["juridicalProcedure"]["wageConfiscationState"] = copy.deepcopy(self.wage_confiscation_template_retaining)
            elif juridicalProcedure == "wageConfiscation" and wageConfiscationState == "executive":
                body["debt"]["juridicalProcedure"]["wageConfiscationState"] = copy.deepcopy(self.wage_confiscation_template_executive)
                body["debt"]["juridicalProcedure"]["wageConfiscationState"]["executiveState"]["objected"] = objected
                body["debt"]["juridicalProcedure"]["wageConfiscationState"]["executiveState"]["significationDate"] = significationDate
            
            body["debt"]["juridicalProcedure"]["paymentInformation"] = copy.deepcopy(self.paymentInformation_template)
            body["debt"]["juridicalProcedure"]["paymentInformation"]["creditor"]["name"] = self.faker.name()
            body["debt"]["juridicalProcedure"]["paymentInformation"]["payReference"] = self.faker.name_female()
            body["debt"]["juridicalProcedure"]["paymentInformation"]["creditor"]["bankAccount"]["iban"] = self.faker.iban()
            body["debt"]["juridicalProcedure"]["paymentInformation"]["creditor"]["bankAccount"]["bic"] = self.faker.bic_code()

        logger.info(f"Creating debt with body: {json.dumps(body)}")
        response = await self.service.v2.debt_files.post(client=self.client, data=body)
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to create debt. Status: {response.status}, Body: {response.body}")
        return response.body

    async def build(self,
        mannerOfCalculation: Literal[
            "mannerOfCalculationWithScales",
            "mannerOfCalculationWithFixedAmount",
            "mannerOfCalculationWithFullSubjectToDebt"],  
        juridicalProcedure:Literal[
            "wageConfiscation",
            "activeWageDelegation",
            "overdueWageDelegation",
            "authenticWageTransfer",
            "privateDeedWageTransfer"
        ],
        startDate: str,
        startAmount: int = 2500,
        numberOfDependentChildren: int = 0,
        objected: bool = False,
        collective_debt: bool = False
    ):
        """Build the debt for the person."""
        if await self._check_person_exists():
            await self.create_debt(
                mannerOfCalculation=mannerOfCalculation,
                juridicalProcedure=juridicalProcedure,
                startDate=startDate,
                startAmount=startAmount,
                numberOfDependentChildren=numberOfDependentChildren,
                objected=objected,
                collective_debt=collective_debt
            )
