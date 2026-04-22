import secrets
from typing import Dict, Literal, List, Optional

from libraries.companyV2 import CompanyV2
from libraries.company_carV2 import CompanyCarV2
from libraries.personV2 import PersonV2
from libraries.agreementV2 import AgreementV2
from resources.actions.wages import WageProcessWorkflow

import logging
logger = logging.getLogger(__name__)

def _get_wage_workflow_params(
    self,
    agreement_ess_reference: Optional[str] = None,
    company_ess_reference: Optional[str] = None,
) -> Dict:
    """Extract parameters needed for WageProcessWorkflow from tracked resources."""
    # Get agreement reference
    if not agreement_ess_reference and self._created_resources["agreements"]:
        agreement_data = self._created_resources["agreements"][-1]
        agreement_ess_reference = agreement_data["agreement_ess_reference"]
    
    # Get company reference
    if not company_ess_reference:
        if self._created_resources["companies"]:
            company_ess_reference = self._created_resources["companies"][-1]["company_ess_reference"]
        elif agreement_ess_reference and self._created_resources["agreements"]:
            agreement_data = next(
                (agr for agr in self._created_resources["agreements"]
                    if agr["agreement_ess_reference"] == agreement_ess_reference),
                None,
            )
            if agreement_data and "service_group" in agreement_data:
                company_ess_reference = agreement_data["service_group"].replace("SG-", "")
    
    if not company_ess_reference:
        tracked_companies = len(self._created_resources["companies"])
        tracked_agreements = len(self._created_resources["agreements"])
        raise ValueError(
            f"Cannot determine company_ess_reference. "
            f"Tracked resources: {tracked_companies} companies, {tracked_agreements} agreements. "
            f"Either provide company_ess_reference explicitly or create a company/agreement first."
        )
    
    # Get ess_agreement and finalization_group
    ess_agreement = None
    finalization_group = self.finalization_group
    
    if agreement_ess_reference and self._created_resources["agreements"]:
        agreement_data = next(
            (agr for agr in self._created_resources["agreements"]
                if agr["agreement_ess_reference"] == agreement_ess_reference),
            None,
        )
        if agreement_data:
            ess_agreement = agreement_data.get("ess_agreement")
            if finalization_group is None:
                finalization_group = agreement_data.get("finalization_group")
    
    return {
        "company_ess_reference": company_ess_reference,
        "ess_agreement": ess_agreement,
        "finalization_group_code": finalization_group,
    }

def get_wage_workflow(
    self,
    agreement_ess_reference: Optional[str] = None,
    company_ess_reference: Optional[str] = None,
) -> WageProcessWorkflow:
    """Get a configured WageProcessWorkflow instance.
    
    Creates a workflow with parameters extracted from tracked resources.
    This allows direct access to all wage workflow methods while still
    benefiting from automatic parameter extraction.
    
    Parameters:
        agreement_ess_reference: Agreement ESS reference (uses last created if not provided)
        company_ess_reference: Company ESS reference (uses last created if not provided)
        
    Returns:
        Configured WageProcessWorkflow instance
        
    Example:
        ```python
        # Create setup
        setup = await factory.create_full_setup(...)
        
        # Get workflow and use directly
        workflow = factory.get_wage_workflow()
        results = await workflow.get_wage_results("2024-01-31")
        await workflow.finalize_employee_wages("2024-01-31")
        ```
    """
    params = self._get_wage_workflow_params(agreement_ess_reference, company_ess_reference)
    
    return WageProcessWorkflow(
        client=self.client,
        **params,
    )

async def create_company(client,
        prefix:str,
        start_date: str|None = None,
        end_date: str|None = None, 
        generate_end_date: bool = True,
        ) -> Dict:
    """
    Creates a company with a unique reference using the provided prefix and random hash, with options for start and end dates.
    :param client: The API client to use for making requests
    :type client: Any
    :param prefix: The prefix to use for generating a unique company reference
    :type prefix: str
    :param start_date: An optional start date for the company (if not provided, a default will be used)
    :type start_date: str | None
    :param end_date: An optional end date for the company (if not provided, a default will be used or generated based on configuration)
    :type end_date: str | None
    :param generate_end_date: Whether to generate an end date if one is not provided (default: True)
    :type generate_end_date: bool
    :return: A dictionary containing the created company data
    :rtype: Dict
    """
    random_hash = secrets.token_hex(2)
    company_lib = CompanyV2(client,
        company_ess_reference=f"{prefix}{random_hash}", 
        generate_end_date=generate_end_date,
        start_date=start_date,
        end_date=end_date)
    company_data = await company_lib.build()
    logger.info(f"Created company with data: {company_data}")
    return company_data

async def create_company_car_for_company(client, 
    company_id:str, 
    car_ref:str, 
    agreement_id: str|None = None,
    fuel_type: str|None = None, 
    agreement_type: Literal["employee", "managing_director"] = "employee"
) -> Dict:
    """
    Creates a company car associated with a given company, with options for agreement association and fuel type.
    :param client: The API client to use for making requests
    :type client: Any
    :param company_id: The ID of the company for which to create the company car
    :type company_id: str
    :param car_ref: The reference to use for generating a unique company car reference
    :type car_ref: str
    :param agreement_id: An optional agreement ID to associate with the company car (default: None)
    :type agreement_id: str | None
    :param fuel_type: The fuel type for the company car (e.g. 'DIESEL', 'PETROL', 'LPG', 'CNG', 'ELECTRIC', 'HYBRID') (default: None)
    :type fuel_type: str | None
    :param agreement_type: The type of agreement to associate with the company car (e.g. 'employee', 'managing_director') (default: 'employee')
    :type agreement_type: Literal["employee", "managing_director"]
    :return: A dictionary containing the created company car data
    :rtype: Dict
    """
    company_car_ref=f"{secrets.token_hex(2)}-{car_ref}"
    company_car_lib = CompanyCarV2(
        client,
        company_id=company_id,
        company_car_ess_reference=company_car_ref,
        fuel_type=fuel_type,
        skip_if_exists=True
    )
    company_car_data = await company_car_lib.build(agreement_id=agreement_id, agreement_type=agreement_type)
    logger.info(f"Assigned company car with data: {company_car_data}")
    return company_car_data

async def update_company_name(client, company_id:str, ess_ref:str, new_name:str) -> Dict:
    random_hash = secrets.token_hex(2)
    company_lib = CompanyV2(client,company_ess_reference=f"{random_hash}", generate_end_date=False)
    update_data = await company_lib.update_name(company_id=company_id, ess_ref=ess_ref, new_name=f"{new_name}{random_hash}")
    return update_data

async def create_person_for_company(
    client, 
    company_id:str, 
    prefix:str,
    with_partner: bool = False,
    age_category: Literal['youth', 'senior']|None = None,
    ssin: str|None = None,
) -> Dict:
    """
    Creates a person associated with a given company.
    :param client: The API client to use for making requests
    :type client: Any
    :param company_id: The ID of the company for which to create the person
    :type company_id: str
    :param prefix: The prefix to use for generating unique references
    :type prefix: str
    :param with_partner: Whether to include a partner for the person (default: False)
    :type with_partner: bool
    :param age_category: The age category for the person (e.g. 'youth', 'senior') (default: None)
    :type age_category: Literal['youth', 'senior'] | None
    :param ssin: The SSIN for the person (default: None)
    :type ssin: str | None
    :return: A dictionary containing the created person data
    :rtype: Dict
    """
    random_hash = secrets.token_hex(2)
    person_lib = PersonV2(
        client,
        company_id=company_id,
        person_ess_reference=f'w{prefix}{random_hash}',
        with_partner=with_partner,
        age_category=age_category,
        ssin=ssin,
        skip_if_exists=True
    )
    person_data = await person_lib.build()
    logger.info(f"Created person with data: {person_data}")
    return person_data

async def create_agreement_for_person(
    client,
    person_id:str,
    company_id:str,
    service_group_id:str,
    prefix:str,
    nature_of_work:str|None = None,
    is_flexi:bool = False,
    is_student: bool = False,
    agreement_type: Literal["employee", "managing_director"] = "employee",
    skip_if_exists: bool = False,
    start_date: str|None = None,
    end_date: str|None = None,
    generate_end_date: bool = True,
    imposed_wage_elements: List[Dict] | None = None,
    overwrite_imposed: bool = False,
    finalization_group: str|None = None,
    nsso_worker_code: str|None = None,
    joint_committee: str|None = None
) -> Dict:
    """
    Creates an agreement for a given person and company, with options for various agreement configurations.
    :param client: The API client to use for making requests
    :type client: Any
    :param person_id: The ID of the person for whom to create the agreement
    :type person_id: str
    :param company_id: The ID of the company for which to create the agreement
    :type company_id: str
    :param service_group_id: The service group ID to associate with the agreement
    :type service_group_id: str
    :param prefix: The prefix to use for generating unique references
    :type prefix: str
    :param nature_of_work: The nature of work for the agreement (e.g. 'WHITE_COLLAR', 'BLUE_COLLAR')
    :type nature_of_work: str | None
    :param is_flexi: Whether the agreement is for a flexible worker
    :type is_flexi: bool
    :param is_student: Whether the agreement is for a student worker
    :type is_student: bool
    :param agreement_type: The type of agreement to create (e.g. 'employee', 'managing_director')
    :type agreement_type: Literal["employee", "managing_director"]
    :param skip_if_exists: Whether to skip creation if an agreement with the same reference already exists
    :type skip_if_exists: bool
    :param start_date: An optional start date for the agreement (if not provided, a default will be used)
    :type start_date: str | None
    :param end_date: An optional end date for the agreement (if not provided, a default will be used or generated based on configuration)
    :type end_date: str | None
    :param generate_end_date: Whether to generate an end date if one is not provided (default: True)
    :type generate_end_date: bool
    :param imposed_wage_elements: A list of wage elements to impose on the agreement (default: None)
    :type imposed_wage_elements: List[Dict] | None
    :param overwrite_imposed: Whether to overwrite existing imposed wage elements if they already exist (default: False)
    :type overwrite_imposed: bool
    :param finalization_group: An optional finalization group to associate with the agreement (default: None)
    :type finalization_group: str | None
    :param nsso_worker_code: An optional NSSO worker code to associate with the agreement (default: None)
    :type nsso_worker_code: str | None
    :param joint_committee: An optional joint committee to associate with the agreement (default: None)
    :type joint_committee: str | None
    :return: A dictionary containing the created agreement data
    :rtype: Dict
    """
    random_hash = secrets.token_hex(2)
    agreementV2 = AgreementV2(
        client,
        person_id=person_id,
        company_id=company_id,
        service_group_id=service_group_id,
        agreement_type=agreement_type,
        nature_of_work=nature_of_work,
        is_flexi=is_flexi,
        is_student=is_student,
        agreement_ess_reference=f"{prefix}-{random_hash}",
        skip_if_exists=skip_if_exists,
        start_date=start_date,
        end_date=end_date,
        generate_end_date=generate_end_date,
        imposed_wage_elements=imposed_wage_elements,
        overwrite_imposed=overwrite_imposed,
        finalization_group=finalization_group,
        nsso_worker_code=nsso_worker_code,
        joint_committee=joint_committee
    )
    agreement_data = await agreementV2.build()
    logger.info(f"Created agreement with data: {agreement_data}")
    return agreement_data

async def validate_wage_results(
        client,
        agreement_ess_reference: str|None = None,
        company_ess_reference: str|None = None,
        wage_validation_end_date: str|None = None,
        timeout_seconds: int = 60,
        poll_interval_seconds: int = 2,
    ) -> Dict:
    wage_workflow = get_wage_workflow(agreement_ess_reference, company_ess_reference)
    #wagesV2 = WageProcessWorkflow(client, ess_agreement=agreement_ess_reference, company_ess_reference=company_ess_reference)
    events = await wage_workflow.validate_wage_results(
        wage_period_end_date=wage_validation_end_date,
        timeout_seconds=timeout_seconds,
        poll_interval_seconds=poll_interval_seconds,)
    logger.info(f"Retrieved wage calculation events: {events}")
    return events

async def get_public_events_for_company(client, company_ess_reference: str, agreement_ess_reference: str|None = None):
    wagesV2 = WageProcessWorkflow(client, ess_agreement=agreement_ess_reference, company_ess_reference=company_ess_reference)
    events = await wagesV2.get_wage_determination_events(company_ess_reference=company_ess_reference)
    return events

async def get_company_data(client, company_ess_reference: str) -> Dict:
    company_lib = CompanyV2(client, company_ess_reference=company_ess_reference)
    company_data = await company_lib.get_company_by_ess_reference(ess_reference=company_ess_reference)
    return company_data

async def create_test_data(
    client, 
    prefix:str,
    start_date: str|None = None,
    end_date: str|None = None,
    generate_end_date: bool = True,
    company_end_date: str|None = None,
    agreement_type: Literal["employee", "managing_director"] = "employee",
    nature_of_work:str|None = None,
    is_flexi:bool = False,
    is_student: bool = False,
    with_company_car: bool = False,
    fuel_type: Literal["DIESEL", "PETROL", "LPG", "CNG", "ELECTRIC", "HYBRID"]|None = None,
    imposed_wage_elements: List[Dict] | None = None,
    overwrite_imposed: bool = False,
    nsso_worker_code: str|None = None,
    joint_committee: str|None = None,
) -> Dict:
    """
    This will create a company, person, (optionally company car) and agreement for testing purposes.
    
    :param client: The API client to use for making requests
    :type client: Any
    :param prefix: the prefix to use for generating unique references
    :type prefix: str
    :param start_date: an optional start date
    :type start_date: str | None
    :param end_date: an optional end date
    :type end_date: str | None
    :param generate_end_date: whether to generate an end date if not provided
    :type generate_end_date: bool
    :param agreement_type: the type of agreement to create
    :type agreement_type: Literal["employee", "managing_director"]
    :param nature_of_work: The nature of work for the agreement
    :type nature_of_work: str | None
    :param is_flexi: Whether the agreement is for a flexible worker
    :type is_flexi: bool
    :param is_student: Whether the agreement is for a student worker
    :type is_student: bool
    :param with_company_car: Whether to include a company car in the test data
    :type with_company_car: bool
    :param fuel_type: The fuel type for the company car (if with_company_car is True)
    :type fuel_type: Literal["DIESEL", "PETROL", "LPG", "CNG", "ELECTRIC", "HYBRID"] | None
    :param imposed_wage_elements: A list of wage elements to impose on the agreement
    :type imposed_wage_elements: List[Dict] | None
    :param overwrite_imposed: Whether to overwrite existing imposed wage elements
    :type overwrite_imposed: bool
    :param nsso_worker_code: An optional NSSO worker code to associate with the agreement
    :type nsso_worker_code: str | None
    :param joint_committee: An optional joint committee to associate with the agreement
    :type joint_committee: str | None
    :return: A dictionary containing the created test data
    :rtype: Dict
    """
    from resources.utils.date_helpers import get_date
    start_date = start_date or get_date(month=1, day=1)
    company_data = await create_company(client, prefix,start_date=start_date, end_date=company_end_date, generate_end_date=generate_end_date)
    company_id = company_data["company_id"]
    service_group_id = company_data["contract_data"]["serviceGroupIds"][f"SG-{company_data["company_ess_reference"]}"]
    person_data = await create_person_for_company(client, company_id, prefix)
    person_id = person_data["person_id"]
    
    if nature_of_work is None:
        nature_of_work = 'WHITE_COLLAR'

    agreement_data = await create_agreement_for_person(
        client,
        finalization_group='FG-1',
        person_id=person_id,
        company_id=company_id,
        start_date=start_date,
        end_date=end_date,
        generate_end_date=generate_end_date,
        service_group_id=service_group_id,
        prefix=prefix,
        agreement_type=agreement_type,
        nature_of_work=nature_of_work,
        is_flexi=is_flexi,
        is_student=is_student,
        imposed_wage_elements=imposed_wage_elements,
        overwrite_imposed=overwrite_imposed,
        nsso_worker_code=nsso_worker_code,
        joint_committee=joint_committee
    )

    if with_company_car:
        company_car_data = await create_company_car_for_company(client, 
            company_id, 
            prefix, 
            agreement_id=agreement_data["agreement_id"],
            fuel_type=fuel_type,
            agreement_type=agreement_type)
    
    wage_validation_end_date = get_date(months=1, day=31)
    
    events = await validate_wage_results(client, 
        agreement_ess_reference=agreement_data["ess_agreement"], 
        company_ess_reference=company_data["company_ess_reference"],
        wage_validation_end_date=wage_validation_end_date)
    
    return {
        "company": company_data,
        "person": person_data,
        "company_car": company_car_data if with_company_car else None,
        "agreement": agreement_data,
        "wage_calculation_events": events
    }