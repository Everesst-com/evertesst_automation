import json
import logging
from typing import Dict, Optional, Literal, List
import copy
from resources.helpers import fake
from resources.services.employer_employee_service import service as EmployerEmployeeService
from libraries.execution_exception import ExecutionException
from libraries.utils import calculate_global_period
logger = logging.getLogger(__name__)

class AgreementV2:
    """Builder for creating employee and managing director agreements."""

    EMPLOYEE_AGREEMENT_TEMPLATE = {
        "structuralEmployeeAgreementEssReference": "",
        "essAgreement": "",       
        "structuralEmploymentPeriod": {},
        "payFrequency": "MONTH",
        "establishmentUnits": [
            {
                "period": {},
                "establishmentUnitNumber": "2194823651",
                "region": "FLANDERS",
            }
        ],
        "paymentInformation": {
            "paymentType": "BANK_TRANSFER",
            "companyBankAccount": {"iban": "", "bic": ""},
            "personBankAccount": {"iban": "", "bic": ""},
        },
        "finalizationGroup": "",
        "skipGuaranteedWageConditions": False,
        "workingTimes": [
            {
                "period": {"startDate": "", "endDate": ""},
                "referenceDate": "1990-01-01",
                "denominator": 0,
                "days": [
                    {"dayNumber": 1, "employmentHours": 0},
                    {"dayNumber": 2, "employmentHours": 0},
                    {"dayNumber": 3, "employmentHours": 0},
                    {"dayNumber": 4, "employmentHours": 0},
                    {"dayNumber": 5, "employmentHours": 0},
                    {"dayNumber": 6},
                    {"dayNumber": 7},
                ],
            }
        ],
        "employmentInformation": {
            "natureOfWork": "",
            "nssoWorkerCode": "",
            "nssoEmployerClassCode": "",
            "jointCommittee": "",
            "retired": False,
            "salesRepresentative": False
        },
        "forceMajeureLegalVacationTransferByCalendarYear": {}
    }

    FLEXI_AGREEMENT_TEMPLATE = {
        "occasionalEmployeeAgreementEssReference": "",
        "essAgreement": "",
        "employmentPeriods": [],
        "payFrequency": "MONTH",
        "establishmentUnits": [
            {
                "period": {},
                "establishmentUnitNumber": "2194823651",
                "region": "FLANDERS",
            }
        ],
        "paymentInformation": {
            "paymentType": "BANK_TRANSFER",
            "companyBankAccount": {"iban": "", "bic": ""},
            "personBankAccount": {"iban": "", "bic": ""},
        },
        "finalizationGroup": "",
        "skipGuaranteedWageConditions": False,
        "workingTimes": [
            {
                "period": {"startDate": "", "endDate": ""},
                "referenceDate": "1990-01-01",
                "denominator": 0,
                "days": [
                    {"dayNumber": 1, "employmentHours": 0},
                    {"dayNumber": 2, "employmentHours": 0},
                    {"dayNumber": 3, "employmentHours": 0},
                    {"dayNumber": 4, "employmentHours": 0},
                    {"dayNumber": 5, "employmentHours": 0},
                    {"dayNumber": 6},
                    {"dayNumber": 7},
                ],
            }
        ],
        "employmentInformation": {
            "natureOfWork": "",
            "nssoWorkerCode": "",
            "nssoEmployerClassCode": "",
            "jointCommittee": "",
            "retired": False,
        },
    }

    IBO_AGREEMENT_TEMPLATE = {
        "individualVocationalTrainingAgreementEssReference": "",
        "essAgreement": "",
        "individualVocationalTrainingDefinedEmploymentPeriod": {},
        "establishmentUnits": [
            {
                "period": {},
                "establishmentUnitNumber": "2194823651",
                "region": "FLANDERS",
            }
        ],
        "payFrequency": "MONTH",
        "paymentInformation": {
            "paymentType": "BANK_TRANSFER",
            "companyBankAccount": {"iban": "", "bic": ""},
            "personBankAccount": {"iban": "", "bic": ""},
        },
        "finalizationGroup": "",
        "workingTimes": [
            {
                "period": {"startDate": "", "endDate": ""},
                "referenceDate": "1990-01-01",
                "denominator": 0,
                "days": [
                    {"dayNumber": 1, "employmentHours": 0},
                    {"dayNumber": 2, "employmentHours": 0},
                    {"dayNumber": 3, "employmentHours": 0},
                    {"dayNumber": 4, "employmentHours": 0},
                    {"dayNumber": 5, "employmentHours": 0},
                    {"dayNumber": 6},
                    {"dayNumber": 7},
                ],
            }
        ]
    }

    MANAGING_DIRECTOR_AGREEMENT_TEMPLATE = {
        "managingDirectorAgreementEssReference": "",
        "essAgreement": "",
        "managingDirectorAgreementPeriod": {},
        "paymentInformation": {
            "paymentType": "BANK_TRANSFER",
            "companyBankAccount": {"iban": "", "bic": ""},
            "personBankAccount": {"iban": "", "bic": ""},
        },
        "finalizationGroup": "",
    }

    EMPLOYEE_BASIC_WAGES_TEMPLATE = {
        "impactedPeriod": {},
        "basicWages": [
            {
                "period": {"startDate": ""},
                "fullTimeBasicWage": None,
                "wageType": "",
                "wageCategoryName": "",
            }
        ],
    }

    EMPLOYEE_IMPOSED_GROSS_WAGE_ELEMENTS_TEMPLATE = {
        "period": {"startDate": "", "endDate": ""},
        "imposedGrossWageElements": [
            {"code": "0591", "period": {"startDate": "", "endDate": ""}, "unitAmount": 1.09},
            {"code": "0691", "period": {"startDate": "", "endDate": ""}, "unitAmount": 6.91},
            {"code": "0698", "period": {"startDate": "", "endDate": ""}},
        ],
    }

    SALES_REP_IMPOSED_GROSS_WAGE_ELEMENTS_TEMPLATE = {
        "period": {"startDate": "", "endDate": ""},
        "imposedGrossWageElements": [
            {"code": "0591", "period": {"startDate": "", "endDate": ""}, "unitAmount": 1.09},
            {"code": "0691", "period": {"startDate": "", "endDate": ""}, "unitAmount": 6.91},
            {"code": "TBD_NON_PERIODIC_COMMISSION_FEE", "period": {"startDate": "", "endDate": ""}, "baseAmount": 500},
            {"code": "0698", "period": {"startDate": "", "endDate": ""}},
        ],
    }

    MANAGING_DIRECTOR_IMPOSED_GROSS_WAGE_ELEMENTS_TEMPLATE = {
        "period": {"startDate": "", "endDate": ""},
        "imposedGrossWageElements": [
            {"code": "0205", "period": {"startDate": "", "endDate": ""}, "baseAmount": 0},
            {"code": "0282", "period": {"startDate": "", "endDate": ""}},
            {"code": "0283", "period": {"startDate": "", "endDate": ""}},
            {"code": "3971", "period": {"startDate": "", "endDate": ""}, "baseAmount": 20},
            {"code": "3972", "period": {"startDate": "", "endDate": ""}, "baseAmount": 20},
            {"code": "0591", "period": {"startDate": "", "endDate": ""}, "units": 15, "unitAmount": 1.09},
            {"code": "0691", "period": {"startDate": "", "endDate": ""}, "units": 15, "unitAmount": 6.91},
        ],
    }

    IBO_IMPOSED_GROSS_WAGE_ELEMENTS_TEMPLATE = {
        "period": {"startDate": "", "endDate": ""},
        "imposedGrossWageElements": [
            {"code": "3295", "period": {"startDate": "", "endDate": ""}, "baseAmount": 1500},
        ]
    }

    def __init__(
        self,
        client,
        person_id: str,
        service_group_id: str,
        company_id: str,
        agreement_id: Optional[str] = None,
        agreement_type: Literal["employee", "IBO", "managing_director"] = "employee",
        is_flexi: bool = False,
        ess_agreement: Optional[str] = None,
        agreement_ess_reference: Optional[str] = None,
        agreement_sequence: Optional[int] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        generate_end_date: bool = True,
        termination_reason: Optional[str] = None,
        nature_of_work: Optional[str] = None,
        is_student: bool = False,
        sales_representative: bool = False,
        nsso_worker_code: Optional[str] = None,
        nsso_employer_class_code: Optional[str] = None,
        joint_committee: Optional[str] = None,
        retired: bool = False,
        working_times_denominator: Optional[float] = None,
        employment_hours: Optional[float] = None,
        finalization_group: Optional[str] = None,
        full_time_basic_wage: Optional[float] = None,
        wage_type: Optional[str] = None,
        wage_category_name: Optional[str] = None,
        imposed_wage_elements: Optional[List[Dict]] = None,
        overwrite_imposed: bool = False,
        skip_if_exists: bool = False,
        validate_responses: bool = True
    ):
        """
        Docstring for __init__
        
        :param client: The API client to use
        :type client: Any
        :param person_id: The ID of the person
        :type person_id: str
        :param service_group_id: The ID of the service group
        :type service_group_id: str
        :param company_id: The ID of the company
        :type company_id: str
        :param agreement_type: The type of agreement
        :type agreement_type: Literal["employee", "IBO", "managing_director"]
        :param is_flexi: Indicates if the agreement is flexi
        :type is_flexi: bool
        :param ess_agreement: The ESS agreement identifier
        :type ess_agreement: Optional[str]
        :param agreement_ess_reference: The ESS reference for the agreement
        :type agreement_ess_reference: Optional[str]
        :param agreement_sequence: The sequence number of the agreement
        :type agreement_sequence: Optional[int]
        :param start_date: The start date of the agreement
        :type start_date: Optional[str]
        :param end_date: The end date of the agreement
        :type end_date: Optional[str]
        :param generate_end_date: Indicates if the end date should be generated
        :type generate_end_date: bool
        :param termination_reason: The reason for termination
        :type termination_reason: Optional[str]
        :param nature_of_work: Nature of work
        :type nature_of_work: Optional[str]
        :param is_student: Indicates if the person is a student
        :type is_student: bool
        :param nsso_worker_code: The NSSO worker code
        :type nsso_worker_code: Optional[str]
        :param nsso_employer_class_code: The NSSO employer class code
        :type nsso_employer_class_code: Optional[str]
        :param joint_committee: The joint committee information
        :type joint_committee: Optional[str]
        :param retired: Indicates if the person is retired
        :type retired: bool
        :param working_times_denominator: The denominator for working times calculation
        :type working_times_denominator: Optional[float]
        :param employment_hours: The number of employment hours
        :type employment_hours: Optional[float]
        :param finalization_group: The finalization group identifier
        :type finalization_group: Optional[str]
        :param full_time_basic_wage: The full-time basic wage amount
        :type full_time_basic_wage: Optional[float]
        :param wage_type: The wage type
        :type wage_type: Optional[str]
        :param wage_category_name: The wage category name
        :type wage_category_name: Optional[str]
        :param imposed_wage_elements: The imposed wage elements
        :type imposed_wage_elements: Optional[List[Dict]]
        :param overwrite_imposed: Indicates if imposed wage elements should be overwritten
        :type overwrite_imposed: bool
        :param skip_if_exists: Indicates if the operation should be skipped if the agreement already exists
        :type skip_if_exists: bool
        :param validate_responses: Indicates if responses should be validated
        :type validate_responses: bool
        """
        self.client = client
        self.service = EmployerEmployeeService
        self.faker = fake
        self.company_id = company_id
        self.agreement_type = agreement_type
        self.is_flexi = is_flexi
        self.ess_agreement = ess_agreement or person_id
        self.overrides: Dict = {}
        self.skip_if_exists = skip_if_exists
        self.was_skipped: bool = False
        self.imposed_wage_elements = imposed_wage_elements
        self.overwrite_imposed = overwrite_imposed
        self.validate_responses = validate_responses
        self.agreement_id = agreement_id
        self.person_id = person_id
        self.service_group_id = service_group_id
        self.salesRepresentative = sales_representative

        if agreement_ess_reference:
            self.agreement_ess_reference = agreement_ess_reference
        else:
            sequence = agreement_sequence if agreement_sequence is not None else 0
            self.agreement_ess_reference = f"{self.ess_agreement}-{sequence}"

        self.start_date = start_date or self.faker.date_between(
            start_date="-2y", end_date="today"
        ).isoformat()

        if end_date is not None:
            self.end_date = end_date
        elif generate_end_date:
            self.end_date = self.faker.date_between(
                start_date="today", end_date="+5y"
            ).isoformat()
        else:
            self.end_date = ""

        self.termination_reason = termination_reason
        self.finalization_group = finalization_group or f"FG_{self.faker.random_int(1, 9)}"

        if agreement_type == "employee":
            self.nature_of_work = nature_of_work or self.faker.random_element(
                elements=("WHITE_COLLAR", "BLUE_COLLAR")
            )
            self.is_student = is_student

            if nsso_worker_code is not None:
                self.nsso_worker_code = nsso_worker_code
            elif is_student:
                self.nsso_worker_code = "840" if self.nature_of_work == "WHITE_COLLAR" else "841"
            elif is_flexi:
                self.nsso_worker_code = "450" if self.nature_of_work == "WHITE_COLLAR" else "050"
            else:
                self.nsso_worker_code = "495" if self.nature_of_work == "WHITE_COLLAR" else "015"

            self.joint_committee = joint_committee or "200"
            if nsso_employer_class_code is None:
                # List of JOINT_COMMITTEE codes:
                # 107: JC for employees in the tailoring industry
                # 109: JC for employees in the confection industry
                # 110: JC for employees in the cleaning industry
                # 120: JC for employees that are not obligated to social security
                # 200: General joint committee for employees in the private sector
                # 227: Joint committee for Audiovisual sector
                # 306: Joint committee for insurance
                # 307: Joint committee for RealEstate
                # 310: Joint committee for financial services
                # 313: Joint committee for pharmacies
                # 336: Joint committee for Liberal professions
                # 341: Joint committee for investment banks
                match self.joint_committee:
                    case "107":
                        self.nsso_employer_class_code = "031"
                    case "109":
                        self.nsso_employer_class_code = "038"
                    case "110":
                        self.nsso_employer_class_code = "049"
                    case "120":
                        self.nsso_employer_class_code = "000"
                    case "227":
                        self.nsso_employer_class_code = "423"
                    case "306":
                        self.nsso_employer_class_code = "130"
                    case "307":
                        self.nsso_employer_class_code = "530"
                    case "310":
                        self.nsso_employer_class_code = "030"
                    case "313":
                        self.nsso_employer_class_code = self.faker.random_element(elements=["135", "235", "335"])
                    case "336":
                        self.nsso_employer_class_code = "035"
                    case "341":
                        self.nsso_employer_class_code = "007"
                    case _:
                        if self.nature_of_work == "WHITE_COLLAR" and not self.is_flexi:
                            self.nsso_employer_class_code = "010"
                        else:
                            self.nsso_employer_class_code = "100"
            else:
                self.nsso_employer_class_code = nsso_employer_class_code

            self.retired = retired
            self.working_times_denominator = working_times_denominator or 40.0
            self.employment_hours = employment_hours or 8.0

            if full_time_basic_wage is not None and wage_category_name is not None:
                raise ValueError(
                    "full_time_basic_wage and wage_category_name are mutually exclusive"
                )

            if wage_category_name is not None:
                self.wage_category_name = wage_category_name
                self.full_time_basic_wage = None
                self.wage_type = wage_type or "MONTHLY_WAGE"
            elif full_time_basic_wage is not None:
                self.full_time_basic_wage = full_time_basic_wage
                self.wage_category_name = ""
                self.wage_type = wage_type or (
                    "MONTHLY_WAGE" if self.nature_of_work == "WHITE_COLLAR" else "HOURLY_WAGE"
                )
            else:
                if self.nature_of_work == "WHITE_COLLAR" and is_flexi is False:
                    self.full_time_basic_wage = full_time_basic_wage or float(2500)
                    self.wage_type = wage_type or "MONTHLY_WAGE"
                else:
                    self.full_time_basic_wage = float(self.faker.random_int(min=15, max=20))
                    self.wage_type = wage_type or "HOURLY_WAGE"
                self.wage_category_name = ""
        elif agreement_type == "IBO":
            self.joint_committee = joint_committee or "200"
            self.working_times_denominator = working_times_denominator or 40.0
            self.employment_hours = employment_hours or 8.0
            self.full_time_basic_wage = full_time_basic_wage or float(2500)
        else:
            self.full_time_basic_wage = full_time_basic_wage or float(2500)

    def _build_structural_employment_period(self) -> Dict:
        if not self.end_date:
            return {
                "@type": "undefinedStructuralEmploymentPeriod",
                "contractualStartDate": self.start_date,
            }

        if self.termination_reason == "END_OF_EMPLOYMENT_DEFINED_PERIOD":
            return {
                "@type": "definedStructuralEmploymentPeriod",
                "contractualStartDate": self.start_date,
                "contractualEndDate": self.end_date,
                "termination": {"@type": "contractualPeriodTermination"},
            }

        if self.termination_reason:
            return {
                "@type": "undefinedStructuralEmploymentPeriod",
                "contractualStartDate": self.start_date,
                "termination": {
                    "@type": "structuralEmploymentPeriodTermination",
                    "date": self.end_date,
                    "reason": self.termination_reason,
                },
            }

        return {
            "@type": "definedStructuralEmploymentPeriod",
            "contractualStartDate": self.start_date,
            "contractualEndDate": self.end_date,
            "termination": {"@type": "contractualPeriodTermination"},
        }

    def _build_occasional_employment_period(self) -> List[Dict]:
        if not self.end_date:
            raise ValueError("End date must be provided for occasional employment periods")

        return [
            {
            "contractualStartDate": self.start_date,
            "contractualEndDate": self.end_date,
            }
        ]

    def with_global_attributes(
        self,
        ess_agreement: Optional[str] = None,
        agreement_ess_reference: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        termination_reason: Optional[str] = None,
        finalization_group: Optional[str] = None,
    ) -> "AgreementV2":
        """Allows setting global attributes that are applied to all steps."""
        if ess_agreement:
            self.ess_agreement = ess_agreement
        if agreement_ess_reference:
            self.agreement_ess_reference = agreement_ess_reference
        if start_date:
            self.start_date = start_date
        if end_date is not None:
            self.end_date = end_date
        if termination_reason:
            self.termination_reason = termination_reason
        if finalization_group:
            self.finalization_group = finalization_group
        return self

    def with_overrides(self, step: str, overrides: Dict) -> "AgreementV2":
        """Allows setting specific overrides for a given step."""
        self.overrides[step] = overrides
        return self

    def _merge_overrides(self, body: Dict, step: str) -> Dict:
        """Merges the base body with any overrides for the given step."""
        if step not in self.overrides:
            return body

        def deep_merge(base: Dict, updates: Dict) -> Dict:
            result = base.copy()
            for key, value in updates.items():
                if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                    result[key] = deep_merge(result[key], value)
                else:
                    result[key] = value
            return result

        return deep_merge(body, self.overrides[step])

    async def _check_agreement_exists(self) -> bool:
        try:
            if self.agreement_type == "employee":
                if self.is_flexi:
                    response = await self.service.test_support.occasional_employee_agreements.by_ess_reference.get(
                        self.client, self.agreement_ess_reference
                    )
                else:
                    response = await self.service.test_support.structural_employee_agreements.by_ess_reference.get(
                        self.client, self.agreement_ess_reference
                    )
            elif self.agreement_type == "IBO":
                response = await self.service.test_support.individual_vocational_training_agreements.by_ess_reference.get(
                    self.client, self.agreement_ess_reference
                )
            else:
                response = await self.service.test_support.managing_director_agreements.by_ess_reference.get(
                    self.client, self.agreement_ess_reference
                )
            return response.body is not None and response.body != {}
        except ExecutionException:
            return False

    async def create_agreement(self) -> "AgreementV2":
        """
        Creates the agreement using the provided attributes.
        """
        if self.skip_if_exists and await self._check_agreement_exists():
            self.was_skipped = True
            if self.agreement_type == "employee":
                if self.is_flexi:
                    response = await self.service.test_support.occasional_employee_agreements.by_ess_reference.get(
                        self.client, self.agreement_ess_reference
                    )
                else:
                    response = await self.service.test_support.structural_employee_agreements.by_ess_reference.get(
                        self.client, self.agreement_ess_reference
                    )
            elif self.agreement_type == "IBO":
                response = await self.service.test_support.individual_vocational_training_agreements.by_ess_reference.get(
                    self.client, self.agreement_ess_reference
                )
            else:
                response = await self.service.test_support.managing_director_agreements.by_ess_reference.get(
                    self.client, self.agreement_ess_reference
                )
            self.agreement_id = response.body.get("agreementId") if response.body else None
            return self

        if self.agreement_type == "employee":
            if self.is_flexi:
                body = copy.deepcopy(self.FLEXI_AGREEMENT_TEMPLATE)
                body["occasionalEmployeeAgreementEssReference"] = self.agreement_ess_reference
                body["employmentPeriods"] = self._build_occasional_employment_period()
            else:
                body = copy.deepcopy(self.EMPLOYEE_AGREEMENT_TEMPLATE)
                body["structuralEmployeeAgreementEssReference"] = self.agreement_ess_reference
                body["structuralEmploymentPeriod"] = self._build_structural_employment_period()
                body["employmentInformation"]["salesRepresentative"] = self.salesRepresentative

            body["essAgreement"] = self.ess_agreement
            body["personId"] = self.person_id
            body["serviceGroupId"] = self.service_group_id
            body["finalizationGroup"] = self.finalization_group

            body["employmentInformation"]["natureOfWork"] = self.nature_of_work
            body["employmentInformation"]["nssoWorkerCode"] = self.nsso_worker_code
            body["employmentInformation"]["nssoEmployerClassCode"] = self.nsso_employer_class_code
            body["employmentInformation"]["jointCommittee"] = self.joint_committee
            body["employmentInformation"]["retired"] = self.retired

            body["paymentInformation"]["companyBankAccount"]["iban"] = self.faker.iban_number()
            body["paymentInformation"]["companyBankAccount"]["bic"] = self.faker.bic_code()
            body["paymentInformation"]["personBankAccount"]["iban"] = self.faker.iban_number()
            body["paymentInformation"]["personBankAccount"]["bic"] = self.faker.bic_code()

            if self.end_date:
                body["workingTimes"][0]["period"]["startDate"] = self.start_date
            else:
                body["workingTimes"][0]["period"]["startDate"] = None

            body["workingTimes"][0]["period"]["endDate"] = self.end_date
            body["workingTimes"][0]["denominator"] = self.working_times_denominator
            for i in range(5):
                body["workingTimes"][0]["days"][i]["employmentHours"] = self.employment_hours

            body = self._merge_overrides(body, "agreement")
            logger.info(f'The agreement body to be created: {json.dumps(body)}')
            if self.is_flexi:
                response = await self.service.v2.occasional_employee_agreements.post(self.client, body)
                if self.validate_responses and response.status != 201:
                    raise ExecutionException(f"Failed to create occasional employee agreement. Status: {response.status}, Body: {response.body}")
                if response.status == 201:
                    agreement_data = await self.service.test_support.occasional_employee_agreements.by_ess_reference.get(
                        self.client, self.agreement_ess_reference
                    )
                    logger.info(f'Occasional agreement data retrieved: {agreement_data.body}')
                    self.agreement_id = agreement_data.body.get("agreementId") if agreement_data.body else None
            else:
                response = await self.service.v2.structural_employee_agreements.post(self.client, body)
                if self.validate_responses and response.status != 201:
                    raise ExecutionException(f"Failed to create structural employee agreement. Status: {response.status}, Body: {response.body}")
                if response.status == 201:
                    agreement_data = await self.service.test_support.structural_employee_agreements.by_ess_reference.get(
                        self.client, self.agreement_ess_reference
                    )
                    logger.info(f'Structural agreement data retrieved: {agreement_data.body}')
                    self.agreement_id = agreement_data.body.get("agreementId") if agreement_data.body else None
        elif self.agreement_type == "IBO":
            body = copy.deepcopy(self.IBO_AGREEMENT_TEMPLATE)
            body["individualVocationalTrainingAgreementEssReference"] = self.agreement_ess_reference
            body["essAgreement"] = self.ess_agreement
            body["personId"] = self.person_id
            body["serviceGroupId"] = self.service_group_id
            body["finalizationGroup"] = self.finalization_group
            # Payment info:
            body["paymentInformation"]["companyBankAccount"]["iban"] = self.faker.iban_number()
            body["paymentInformation"]["companyBankAccount"]["bic"] = self.faker.bic_code()
            body["paymentInformation"]["personBankAccount"]["iban"] = self.faker.iban_number()
            body["paymentInformation"]["personBankAccount"]["bic"] = self.faker.bic_code()
            # Joint committee
            body["jointCommittee"] = self.joint_committee
            # NSSO codes and nature of work are not applicable for IBO agreements, so they are omitted here.
            # Employment period
            body["individualVocationalTrainingDefinedEmploymentPeriod"]= {
                "startDate": self.start_date,
                "endDate": self.end_date,
                "termination":{
                   "@type": "contractualPeriodTermination"
                }
            }
            # Working times
            if self.end_date:
                body["workingTimes"][0]["period"]["startDate"] = self.start_date
            else:
                body["workingTimes"][0]["period"]["startDate"] = None
            body["workingTimes"][0]["period"]["endDate"] = self.end_date
            body["workingTimes"][0]["denominator"] = self.working_times_denominator
            for i in range(5):
                body["workingTimes"][0]["days"][i]["employmentHours"] = self.employment_hours
            # Create the agreement
            body = self._merge_overrides(body, "agreement")
            logger.info(f'The agreement body to be created: {json.dumps(body)}')
            response = await self.service.v2.individual_vocational_training_agreements.post(self.client, body)
            if self.validate_responses and response.status != 201:
                raise ExecutionException(f"Failed to create IBO agreement. Status: {response.status}, Body: {response.body}")
            if response.status == 201:
                agreement_data = await self.service.test_support.individual_vocational_training_agreements.by_ess_reference.get(
                    self.client, self.agreement_ess_reference
                )
                logger.info(f'IBO agreement data retrieved: {agreement_data.body}')
                self.agreement_id = agreement_data.body.get("agreementId") if agreement_data.body else None
        else:
            body = copy.deepcopy(self.MANAGING_DIRECTOR_AGREEMENT_TEMPLATE)
            body["managingDirectorAgreementEssReference"] = self.agreement_ess_reference
            body["essAgreement"] = self.ess_agreement
            body["finalizationGroup"] = self.finalization_group
            body["managingDirectorAgreementPeriod"] = {
                "startDate": self.start_date,
                "endDate": self.end_date,
            }

            body["paymentInformation"]["companyBankAccount"]["iban"] = self.faker.iban_number()
            body["paymentInformation"]["companyBankAccount"]["bic"] = self.faker.bic_code()
            body["paymentInformation"]["personBankAccount"]["iban"] = self.faker.iban_number()
            body["paymentInformation"]["personBankAccount"]["bic"] = self.faker.bic_code()
            body["personId"] = self.person_id
            body["serviceGroupId"] = self.service_group_id

            body = self._merge_overrides(body, "agreement")
            response = await self.service.v2.managing_director_agreements.post(self.client, body)
            if self.validate_responses and response.status != 201:
                raise ExecutionException(f"Failed to create managing director agreement. Status: {response.status}, Body: {response.body}")
            if response.status == 201:
                agreement_data = await self.service.test_support.managing_director_agreements.by_ess_reference.get(
                    self.client, self.agreement_ess_reference
                )
                logger.info(f'Managing director agreement data retrieved: {agreement_data.body}')
            self.agreement_id = agreement_data.body.get("agreementId") if response.body else None

        # await asyncio.sleep(2.0)
        return self

    async def add_basic_wages(
        self,
        full_time_basic_wage: Optional[float] = None,
        wage_type: Optional[str] = None,
        wage_category_name: Optional[str] = None,
        start_date: Optional[str] = "",
        end_date: Optional[str] = "",
    ) -> Dict:
        """This method adds basic wages to an employee agreement."""
        if self.agreement_type != "employee":
            raise ValueError("Basic wages can only be added to employee agreements")

        body = copy.deepcopy(self.EMPLOYEE_BASIC_WAGES_TEMPLATE)
        body["basicWages"][0]["period"]["startDate"] = start_date
        body["basicWages"][0]["period"]["endDate"] = end_date
        body["basicWages"][0]["fullTimeBasicWage"] = full_time_basic_wage or self.full_time_basic_wage
        body["basicWages"][0]["wageType"] = wage_type or self.wage_type
        body["basicWages"][0]["wageCategoryName"] = wage_category_name or self.wage_category_name

        body = self._merge_overrides(body, "basic_wages")
        logger.info(f"Adding basic wages with body: {json.dumps(body)}")
        if self.is_flexi:
            response = await self.service.v2.occasional_employee_agreements.by_id.basic_wages.put(
                self.client, self.agreement_id, body
            )
        else:
            response = await self.service.v2.structural_employee_agreements.by_id.basic_wages.put(
                self.client, self.agreement_id, body
            )

        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to add basic wages. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    def _build_imposed_elements_body(self) -> Dict:
        if self.overwrite_imposed and self.imposed_wage_elements:
            body = {
                "period": calculate_global_period(self.imposed_wage_elements),
                "imposedGrossWageElements": [],
            }
        else:
            if self.agreement_type == "employee" and not self.salesRepresentative:
                body = copy.deepcopy(self.EMPLOYEE_IMPOSED_GROSS_WAGE_ELEMENTS_TEMPLATE)
            elif self.agreement_type == "employee" and self.salesRepresentative:
                body = copy.deepcopy(self.SALES_REP_IMPOSED_GROSS_WAGE_ELEMENTS_TEMPLATE)
            elif self.agreement_type == "IBO":
                body = copy.deepcopy(self.IBO_IMPOSED_GROSS_WAGE_ELEMENTS_TEMPLATE)
                body["imposedGrossWageElements"][0]["baseAmount"] = self.full_time_basic_wage
            else:
                body = copy.deepcopy(self.MANAGING_DIRECTOR_IMPOSED_GROSS_WAGE_ELEMENTS_TEMPLATE)
                body["period"]["startDate"] = self.start_date
                body["period"]["endDate"] = self.end_date
                body["imposedGrossWageElements"][0]["baseAmount"] = self.full_time_basic_wage

            for element in body["imposedGrossWageElements"]:
                element["period"]["startDate"] = self.start_date
                element["period"]["endDate"] = self.end_date

        if self.imposed_wage_elements:
            if self.overwrite_imposed:
                body["imposedGrossWageElements"] = []

            for custom_element in self.imposed_wage_elements:
                element = copy.deepcopy(custom_element)
                if self.overwrite_imposed:
                    body["imposedGrossWageElements"].append(element)
                else:
                    existing_idx = next(
                        (i for i, e in enumerate(body["imposedGrossWageElements"])
                            if e.get("code") == element.get("code")),
                        None,
                    )
                    if existing_idx is not None:
                        body["imposedGrossWageElements"][existing_idx] = element
                    else:
                        body["imposedGrossWageElements"].append(element)

        return body

    async def add_imposed_gross_wage_elements(
        self,
        imposed_wage_elements: Optional[List[Dict]] = None,
        overwrite_imposed: bool = False,
    ) -> Dict:
        """Adds imposed gross wage elements to the agreement."""
        if imposed_wage_elements and overwrite_imposed:
            self.imposed_wage_elements = imposed_wage_elements
            self.overwrite_imposed = overwrite_imposed

        body = self._build_imposed_elements_body()
        body = self._merge_overrides(body, "imposed_gross_wage_elements")
        logger.info(f"Adding imposed gross wage elements with body: {json.dumps(body)}")
        if self.agreement_type == "employee":
            if self.is_flexi:
                response = await self.service.v2.occasional_employee_agreements.by_id.imposed_gross_wage_elements.put(
                    self.client, self.agreement_id, body
                )
            else:
                response = await self.service.v2.structural_employee_agreements.by_id.imposed_gross_wage_elements.put(
                    self.client, self.agreement_id, body
                )
        elif self.agreement_type == "IBO":
            response = await self.service.v2.individual_vocational_training_agreements.by_id.imposed_gross_wage_elements.put(
                self.client, self.agreement_id, body
            )
        else:
            response = await self.service.v2.managing_director_agreements.by_id.imposed_gross_wage_elements.put(
                self.client, self.agreement_id, body
            )

        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to add imposed gross wage elements. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    async def add_activation_allowance(
        self,
        start_date: str,
        type_code: Literal["ACTIVA_BRUSSELS", "ACTIVA_BRUSSELS_PLUS", "ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY"],
    ) -> Dict:
        """Add activation allowance to an employee agreement.
        
        Parameters:
            start_date: Start date for the allowance (YYYY-MM-DD)
            type_code: Type of activation allowance 
                (ACTIVA_BRUSSELS, ACTIVA_BRUSSELS_PLUS, or ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY)
        """
        if self.agreement_type != "employee":
            raise ValueError("Activation allowances can only be added to employee agreements")

        if self.is_flexi:
            raise ValueError("Activation allowances cannot be added to flexi agreements")

        body = {
            "allowance": {
                "startDate": start_date,
                "type": type_code,
            }
        }

        response = await self.service.v2.structural_employee_agreements.by_id.activation_allowance.put(
            self.client, self.agreement_id, body
        )

        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to add activation allowance. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    async def create_2nd_agreement(self, start_date: str, end_date: Optional[str] = None) -> Dict:
        """
        Creates a second agreement for the same person with a new ESS reference.
        """
        agreement_sequence = int(self.agreement_ess_reference[-1])+1
        self.agreement_ess_reference = f"{self.ess_agreement[:-2]}-{agreement_sequence}"
        logger.info(f"Creating second agreement with ESS reference: {self.agreement_ess_reference}")
        self.start_date = start_date
        self.end_date = end_date

        await self.create_agreement()

        if not self.was_skipped:
            if self.agreement_type == "employee":
                await self.add_basic_wages()

        if self.imposed_wage_elements or not self.was_skipped:
            await self.add_imposed_gross_wage_elements()

        return {
            "agreement_id": self.agreement_id,
            "company_id": self.company_id,
            "agreement_ess_reference": self.agreement_ess_reference,
            "ess_agreement": self.ess_agreement,
            "agreement_type": self.agreement_type,
            "is_flexi": self.is_flexi,
            "person_id": self.person_id,
            "service_group_id": self.service_group_id,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "termination_reason": self.termination_reason,
            "finalization_group": self.finalization_group,
            "skipped": self.was_skipped,
        }

    async def build(self) -> Dict:
        """Builds the agreement and applies all specified configurations."""
        await self.create_agreement()

        # Only employee and managing director agreements can have basic wages
        if self.agreement_type != "IBO":
            if not self.was_skipped:
                if self.agreement_type == "employee":
                    await self.add_basic_wages()

        if self.imposed_wage_elements or not self.was_skipped:
            await self.add_imposed_gross_wage_elements()

        return {
            "agreement_id": self.agreement_id,
            "company_id": self.company_id,
            "agreement_ess_reference": self.agreement_ess_reference,
            "ess_agreement": self.ess_agreement,
            "agreement_type": self.agreement_type,
            "nature_of_work": self.nature_of_work if self.agreement_type == "employee" else None,
            "is_flexi": self.is_flexi if self.agreement_type == "employee" else None,
            "person_id": self.person_id,
            "service_group_id": self.service_group_id,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "termination_reason": self.termination_reason,
            "finalization_group": self.finalization_group,
            "skipped": self.was_skipped,
        }
