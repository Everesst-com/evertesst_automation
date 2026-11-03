import logging
from typing import Optional, Dict
import httpx
from resources.helpers import fake
from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.services.contributions_deductions_component import service as ContributionsDeductionsService
from resources.utils.date_helpers import convert_to_iso_format

from libraries.execution_exception import ExecutionException

logger = logging.getLogger(__name__)

class CompanyV2:
    """Builder for creating a company with all required steps."""

    def __init__(
        self,
        client,
        company_ess_reference: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        generate_end_date: bool = True,
        skip_if_exists: bool = False,
        validate_responses: bool = True,
        transferred_employer_target_group_deductions: Optional[Dict] = None,
        order_automatically: bool = False,
    ):
        self.client = client
        self.service = EmployerEmployeeService
        self.contributions_deductions_service = ContributionsDeductionsService
        self.faker = fake
        self.onboarding_id: Optional[str] = None
        self.company_id: Optional[str] = None
        self.contract_id: Optional[str] = None
        self.overrides: Dict = {}
        self.skip_if_exists = skip_if_exists
        self.skipped_steps: list[str] = []
        self.order_automatically = order_automatically
        self.company_ess_reference = company_ess_reference
        self.start_date = (
            start_date
            or self.faker.date_between(start_date="-2y", end_date="today").isoformat()
        )

        if end_date is not None:
            self.end_date = end_date
        elif generate_end_date:
            self.end_date = self.faker.date_between(
                start_date="today", end_date="+5y"
            ).isoformat()
        else:
            self.end_date = ""

        self.start_year = int(self.start_date[:4])
        self.end_year = int(self.end_date[:4]) if self.end_date else None
        self.validate_responses = validate_responses
        self.transferred_employer_target_group_deductions = transferred_employer_target_group_deductions
        self.contract_ess_reference = f"CONT-{self.company_ess_reference}"
        self.contract_data = None
        self.employer_target_group_deduction_rights = None
        self.person_onboarding_id = None
        self.service_group = None
        self.company_number = None

    def with_global_attributes(
            self,
            company_ess_reference: Optional[str] = None,
            start_date: Optional[str] = None,
            end_date: Optional[str] = None,
    ) -> "CompanyV2":
        """Override global attributes."""
        if company_ess_reference:
            self.company_ess_reference = company_ess_reference
        if start_date:
            self.start_date = start_date
            self.start_year = int(start_date[:4])
        if end_date:
            self.end_date = end_date
            self.end_year = int(end_date[:4]) if end_date else None
        return self

    def determine_quarter(self, date_str: str) -> str:
        """Determine the quarter for a given date string."""
        month = int(date_str[5:7])
        year = date_str[:4]
        quarter = (month - 1) // 3 + 1
        return f"{year}{quarter}"

    def with_overrides(self, step: str, overrides: Dict) -> "CompanyV2":
        """Set field overrides for a specific step."""
        self.overrides[step] = overrides
        return self

    def _merge_overrides(self, body: Dict, step: str) -> Dict:
        """Deep merge overrides into the body."""
        if step not in self.overrides:
            return body

        def deep_merge(base: Dict, updates: Dict) -> Dict:
            result = base.copy()
            for key, value in updates.items():
                if (
                    key in result
                    and isinstance(result[key], dict)
                    and isinstance(value, dict)
                ):
                    result[key] = deep_merge(result[key], value)
                else:
                    result[key] = value
            return result

        return deep_merge(body, self.overrides[step])

    async def _check_company_exists(self) -> bool:
        """Check if company already exists."""
        try:
            response = await self.service.test_support.companies.by_ess_reference.get(
                self.client, self.company_ess_reference
            )
            logger.info(f"Check company exists response: {response.body}")
            return response.body is not None and response.body != {}
        except httpx.HTTPError:
            return False

    async def _check_contract_exists(self) -> bool:
        """Check if contract already exists."""
        try:
            response = await self.service.test_support.contracts.by_ess_reference.get(
                self.client, self.contract_ess_reference
            )
            logger.info(f"Check contract exists response: {response.body}")
            return response.body is not None and response.body != {}
        except httpx.HTTPError:
            return False

    async def create_onboarding(self) -> "CompanyV2":
        """Create company onboarding."""
        if self.skip_if_exists:
            company_exists = await self._check_company_exists()

            if company_exists:
                self.skipped_steps.extend([
                    "onboarding", "company", "social_security",
                    "target_group_deductions", "finish", "approve",
                ])
                if company_exists:
                    response = await self.service.test_support.companies.by_ess_reference.get(
                        self.client, self.company_ess_reference
                    )
                    self.company_id = response.body.get("companyId") if response.body else None
                return self

        body = {
            "companyEssReference": self.company_ess_reference,
            "expectedOnboardedPersonEssReferences": [],
        }
        body = self._merge_overrides(body, "onboarding")
        response = await self.service.v1.company_onboardings.post(self.client, body)
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to create onboarding. Status: {response.status}, Body: {response.body}")
        logger.info(f"Company onboarding creation response: {response.status} - {response.body}")
        self.onboarding_id = response.body["id"]
        return self

    async def create_onboarding_with_person(self, person_ess_reference: str) ->"CompanyV2":
        """Create company onboarding with specific person."""
        if self.skip_if_exists:
            company_exists = await self._check_company_exists()

            if company_exists:
                self.skipped_steps.extend([
                    "onboarding", "company", "social_security",
                    "target_group_deductions", "finish", "approve",
                ])
                if company_exists:
                    response = await self.service.test_support.companies.by_ess_reference.get(
                        self.client, self.company_ess_reference
                    )
                    self.company_id = response.body.get("companyId") if response.body else None
                return self

        body = {
            "companyEssReference": self.company_ess_reference,
            "expectedOnboardedPersonEssReferences": [person_ess_reference],
        }
        body = self._merge_overrides(body, "onboarding")
        response = await self.service.v1.company_onboardings.post(self.client, body)
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to create onboarding. Status: {response.status}, Body: {response.body}")
        self.onboarding_id = response.body["id"]
        return self

    async def create_person_onboarding(self, person_ess_reference: str) -> "CompanyV2":
        """Create person onboarding."""
        body = {
            "personEssReference": person_ess_reference,
        }
        response = await self.service.v2.company_onboardings.by_id.person_onboardings.post(self.client, self.onboarding_id, body)
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to finish person onboarding. Status: {response.status}, Body: {response.body}")
        self.person_onboarding_id = response.body["id"]
        return self

    async def finish_person_onboarding(self, person_ess_reference: str) -> "CompanyV2":
        """Finish person onboarding."""
        body = {
            "personEssReference": person_ess_reference,
        }
        response = await self.service.v2.company_onboardings.by_id.person_onboardings.by_person_onboarding_id.finish.put(
            self.client, self.onboarding_id, self.person_onboarding_id, body
        )
        if self.validate_responses and response.status != 204:
            raise ExecutionException(f"Failed to finish person onboarding. Status: {response.status}, Body: {response.body}")
        return self

    async def fail_person_onboarding(self, reason:str):
        """Fail person onboarding."""
        body = {
            "personOnboardingError": reason
        }
        response = await self.service.v2.company_onboardings.by_id.person_onboardings.by_person_onboarding_id.fail.put(
            self.client, self.onboarding_id, self.person_onboarding_id, body
        )
        if self.validate_responses and response.status != 204:
            raise ExecutionException(f"Failed to fail person onboarding. Status: {response.status}, Body: {response.body}")
        return self

    async def create_company(self) -> "CompanyV2":
        """Create company details."""
        if "company" in self.skipped_steps:
            return self

        if self.skip_if_exists and await self._check_company_exists():
            self.skipped_steps.append("company")
            response = await self.service.test_support.companies.by_ess_reference.get(
                self.client, self.company_ess_reference
            )
            self.company_id = response.body.get("companyId") if response.body else None
            return self
        self.company_number = self.faker.company_number()
        body = {
            "address": {
                "city": self.faker.city(),
                "countryCode": "BE",
                "houseNumber": str(self.faker.random_int(min=1, max=200)),
                "postalCode": self.faker.postcode(),
                "street": self.faker.street_name(),
            },
            "essReference": self.company_ess_reference,
            "paymentReference": f"PAY-{self.company_ess_reference}"[:13],
            "name": self.company_ess_reference,
            "companyNumber": self.company_number,
            "officialLanguage": "DUTCH",
            "fiscalInformation": {
                "fiscalReference": self.company_ess_reference,
                "fiscalPeriodicity": [
                    {
                        "startYear": self.start_year,
                        "endYear": self.end_year,
                        "fiscalDeclarationPeriodicity": "MONTH",
                    }
                ],
            },
            "everesstStartDate": self.start_date,
        }

        body = self._merge_overrides(body, "company")
        logger.info(f"Creating company with body: {body}")
        response = await self.service.v1.companies.post(self.client, body)
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to create company. Status: {response.status}, Body: {response.body}")
        logger.info(f"Company creation response: {response.status} - {response.body}")
        if response.status == 201:
            self.company_id = response.body.get("id")
            if not self.company_id:
                company_data = await self.service.test_support.companies.by_ess_reference.get(
                    self.client, self.company_ess_reference
                )
                logger.info(f"company_data: {company_data}")
                self.company_id = company_data.body.get("companyId") if company_data.body else None
        return self

    async def create_social_security_employer(self) -> "CompanyV2":
        """Create social security employer information."""
        if "social_security" in self.skipped_steps or "company" in self.skipped_steps:
            return self

        body = {
            "nssoReference": self.company_ess_reference,
            "nssoNumber": {"value": self.faker.nsso_number()},
            "socialSecurityEmployerInformation": {
                "socialSecurityEmployerClasses": [
                    {
                        "code": "007",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "010",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "030",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "035",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "100",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "130",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "135",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "200",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "210",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "235",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "335",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "423",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                    {
                        "code": "530",
                        "fsoCodes": [
                            {
                                "period": {
                                    "startDate": self.start_date,
                                    "endDate": self.end_date,
                                },
                                "fsoCode": "C",
                            }
                        ],
                    },
                ],
                "importancyCodes": [
                    {
                        "period": {
                            "startDate": self.start_date,
                            "endDate": self.end_date,
                        },
                        "importancyCode": "4",
                    }
                ],
            },
        }
        body = self._merge_overrides(body, "social_security")
        logger.info(f"Creating social security employer with body: {body}")
        response = await self.service.v2.companies.by_id.social_security_employer.post(
            self.client, self.company_id, body
        )
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to create social security employer. Status: {response.status}, Body: {response.body}")
        return self

    async def create_employer_target_group_deductions(self) -> "CompanyV2":
        """Create employer target group deductions."""
        if "target_group_deductions" in self.skipped_steps or "company" in self.skipped_steps:
            return self

        # Use custom body if provided, otherwise use default
        if self.transferred_employer_target_group_deductions:
            body = self.transferred_employer_target_group_deductions
        else:
            body = {
                "rights": {
                    "firstEmployeeTargetGroupDeductionRight": {
                        "actionRight": "APPLY"
                    },
                    "secondEmployeeTargetGroupDeductionRight": {
                        "actionRight": "AWAITING_INFO_CUSTOMER"
                    },
                    "thirdEmployeeTargetGroupDeductionRight": {
                        "actionRight": "AWAITING_INFO_CUSTOMER"
                    },
                    "fourthEmployeeTargetGroupDeductionRight": {
                        "actionRight": "AWAITING_INFO_CUSTOMER"
                    },
                    "fifthEmployeeTargetGroupDeductionRight": {
                        "actionRight": "AWAITING_INFO_CUSTOMER"
                    },
                    "sixthEmployeeTargetGroupDeductionRight": {
                        "actionRight": "AWAITING_INFO_CUSTOMER"
                    },
                },
                "numberOfEmployees": [
                    {
                        "period": {"startDate": "1900-01-01", "endDate": "2060-01-01"},
                        "numberOfEmployees": 0,
                    }
                ],
            }

        body = self._merge_overrides(body, "target_group_deductions")
        response = await self.service.v2.companies.by_id.transferred_employer_target_group_deductions.post(
            self.client, self.company_id, body
        )
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to create target group deductions. Status: {response.status}, Body: {response.body}")
        return self

    async def finish(self) -> "CompanyV2":
        """Finish the company onboarding."""
        if "finish" in self.skipped_steps or "company" in self.skipped_steps:
            return self

        response = await self.service.v2.company_onboardings.by_id.finish.put(
            self.client, self.onboarding_id
        )
        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to finish onboarding. Status: {response.status}, Body: {response.body}")
        return self

    async def approve(self) -> "CompanyV2":
        """Approve the company onboarding."""
        if "approve" in self.skipped_steps or "company" in self.skipped_steps:
            return self

        response = await self.service.v2.company_onboardings.by_id.approve.put(
            self.client, self.onboarding_id
        )
        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to approve onboarding. Status: {response.status}, Body: {response.body}")
        return self

    async def fail(self, reason:str):
        """
        Fail the company onboarding.
        """
        body = {
            "companyOnboardingError": reason
        }
        response = await self.service.v2.company_onboardings.by_id.fail.put(
            self.client, self.onboarding_id, body
        )
        if self.validate_responses and response.status != 204:
            raise ExecutionException(f"Failed to fail onboarding. Status: {response.status}, Body: {response.body}")
        return self

    async def create_contract(self) -> "CompanyV2":
        """Create a contract for the company."""
        if self.skip_if_exists and await self._check_contract_exists():
            self.skipped_steps.append("contract")
            response = await self.service.test_support.contracts.by_ess_reference.get(
                self.client, self.contract_ess_reference
            )
            self.contract_id = response.body.get("contractId") if response.body else None
            self.contract_data = response.body
            return self

        self.service_group = f"SG-{self.company_ess_reference}"

        body = {
            "companyEssReference": self.company_ess_reference,
            "essReference": self.contract_ess_reference,
            "startDate": self.start_date,
            "serviceGroups": [
                {
                    "essReference": self.service_group,
                    "wageCalculationServicePeriod": {"startDate": self.start_date},
                    "orderMealVouchersService": {
                        "period": {"startDate": self.start_date},
                        "provider": "EDENRED",
                        "orderAutomatically": self.order_automatically,
                    },
                    "orderEcoVouchersService": {
                        "period": {"startDate": self.start_date},
                        "provider": "EDENRED",
                        "orderAutomatically": self.order_automatically,
                    },
                }
            ],
            "companyId": self.company_id,
        }
        body = self._merge_overrides(body, "contract")
        response = await self.service.v2.contracts.post(self.client, body)
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to create contract. Status: {response.status}, Body: {response.body}")
        else:
            response = await self.service.test_support.contracts.by_ess_reference.get(self.client, self.contract_ess_reference)
        self.contract_data = response.body
        return self

    async def update_name(self, company_id, ess_ref:str, new_name: str) -> Dict:
        """Update the company name."""
        body={
            "name": new_name
        }
        response = await self.service.v2.companies.by_id.name.put(self.client, company_id, body)
        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to update company name. Status: {response.status}, Body: {response.body}")

        response = await self.service.test_support.companies.by_ess_reference.get(self.client, ess_ref)
        logger.info(f"Updated company data: {response.body}")
        return response.body

    async def _check_target_group_deduction_rights_exist(self, quarter:str) -> bool:
        """Check if target group deduction rights already exist."""
        try:
            response = await self.contributions_deductions_service.v1.employer_target_group_deduction_rights.get(
                client=self.client,
                ess_reference=self.company_ess_reference,
                quarter_year=quarter[:4],
                quarter_ordinal=quarter[4:]
            )
            logger.info(f'response is: {response.body}')
            return response.body is not None and response.body != {}
        except httpx.HTTPError:
            return False

    async def _initialize_target_group_deduction_rights(self) -> Dict:
        """Initialize target group deduction rights."""
        quarter = self.determine_quarter(self.start_date)
        body = {
            "quarter": quarter,
            "essReference": self.company_ess_reference
        }
        response = await self.contributions_deductions_service.v1.employer_target_group_deduction_rights.post(self.client, body)
        if self.validate_responses and response.status != 204:
            raise ExecutionException(f"Failed to initialize target group deduction rights. Status: {response.status}, Body: {response.body}")
        return response.body

    async def create_employer_target_group_deduction_rights(self) -> "CompanyV2":
        """Create employer target group deduction rights."""
        quarter = self.determine_quarter(self.start_date)
        if await self._check_target_group_deduction_rights_exist(quarter):
            await self._initialize_target_group_deduction_rights()

        body = {
            "quarter": quarter,
            "essReference": self.company_ess_reference,
            "editedRights": [
                {
                    "rightType": 1,
                    "actionRight": "APPLY",
                    "startDate": convert_to_iso_format(self.start_date),
                    "startQuarter": quarter,
                    "endQuarter": "",
                    "numberOfQuartersAppliedBeforeOnboarding": 0,
                    "numberOfQuartersApplied": 0
                }
            ]
        }
        logger.info(f"Creating employer target group deduction rights with body: {body}")
        response = await self.contributions_deductions_service.v1.employer_target_group_deduction_rights.put(
            self.client, body
        )
        if self.validate_responses and response.status != 204:
            raise ExecutionException(f"Failed to create employer target group deduction rights. Status: {response.status}, Body: {response.body}")

        response = await self.contributions_deductions_service.v1.employer_target_group_deduction_rights.get(
            client=self.client,
            ess_reference=self.company_ess_reference,
            quarter_year=quarter[:4],
            quarter_ordinal=quarter[4:]
        )
        self.employer_target_group_deduction_rights = response.body
        return self

    async def build(self) -> Dict:
        """Execute all steps and return company data."""
        await self.create_onboarding()
        await self.create_company()
        await self.create_social_security_employer()
        await self.create_employer_target_group_deductions()
        await self.finish()
        await self.approve()
        await self.create_contract()
        await self.create_employer_target_group_deduction_rights()

        return {
            "onboarding_id": self.onboarding_id,
            "company_number": self.company_number,
            "company_id": self.company_id,
            "contract_data": self.contract_data,
            "company_ess_reference": self.company_ess_reference,
            "contract_ess_reference": self.contract_ess_reference,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "employer_target_group_deduction_rights": self.employer_target_group_deduction_rights,
            "skipped": self.skipped_steps if self.skip_if_exists else [],
        }

    async def get_contract_of_company(self, company_id: str) -> Dict:
        """This will get the contract details pf a company"""
        response = await self.service.test_support.contracts.get(self.client)
        logger.info(f"Contracts for company_id {company_id}: {response.body}")
        contract = next((contract for contract in response.body if contract.get("companyId") == company_id), None)
        return contract if contract else {}

    async def get_company_by_ess_reference(self, ess_reference: str) -> Dict:
        """This will get the company details using the ess_ref"""
        response = await self.service.test_support.companies.by_ess_reference.get(self.client, ess_reference=ess_reference)
        if response.body is not None and response.body != {}:
            contract = await self.get_contract_of_company(response.body.get("companyId"))
            return {
                "onboarding_id": response.body.get("onboardingId"),
                "company_number": response.body.get("companyNumber"),
                "company_id": response.body.get("companyId"),
                "contract_data": response.body.get("contractData"),
                "company_ess_reference": response.body.get("essReference"),
                "contract_ess_reference": contract.get("essReference"),
                "service_group_ess_reference": contract["serviceGroups"][0]["essReference"],
                "service_group_id": contract["serviceGroups"][0]["serviceGroupId"],
                "start_date": response.body.get("everesstStartDate"),
                "end_date": "",
                "skipped": [],
            }

        return {}
