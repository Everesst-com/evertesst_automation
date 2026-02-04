import secrets
from typing import Dict, Literal, List

from libraries.companyV2 import CompanyV2
from libraries.company_carV2 import CompanyCarV2
from libraries.personV2 import PersonV2
from libraries.agreementV2 import AgreementV2
import logging
logger = logging.getLogger(__name__)




async def create_company(client,prefix:str, generate_end_date: bool = True) -> Dict:
    random_hash = secrets.token_hex(2)
    company_lib = CompanyV2(client,company_ess_reference=f"{prefix}{random_hash}", generate_end_date=generate_end_date)
    company_data = await company_lib.build()
    logger.info(f"Created company with data: {company_data}")
    return company_data

async def create_company_car_for_company(client, company_id:str, car_ref:str) -> Dict:
    company_car_ref=f"{secrets.token_hex(2)}-{car_ref}"
    company_car_lib = CompanyCarV2(
        client,
        company_id=company_id,
        company_car_ess_reference=company_car_ref,
        skip_if_exists=True
    )
    company_car_data = await company_car_lib.build()
    logger.info(f"Created company car with data: {company_car_data}")
    return company_car_data

async def update_company_name(client, company_id:str, ess_ref:str, new_name:str) -> Dict:
    random_hash = secrets.token_hex(2)
    company_lib = CompanyV2(client,company_ess_reference=f"{random_hash}", generate_end_date=False)
    update_data = await company_lib.update_name(company_id=company_id, ess_ref=ess_ref, new_name=f"{new_name}{random_hash}")
    return update_data

async def create_person_for_company(client, company_id:str, prefix:str) -> Dict:
    random_hash = secrets.token_hex(2)
    person_ess_reference=f"{prefix}{random_hash}"
    
    person_lib = PersonV2(
        client,
        company_id=company_id,
        person_ess_reference=person_ess_reference,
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
) -> Dict:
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
        agreement_ess_reference=f"{prefix}-AGR-{random_hash}",
        skip_if_exists=skip_if_exists,
        start_date=start_date,
        end_date=end_date,
        generate_end_date=generate_end_date,
        imposed_wage_elements=imposed_wage_elements,
        overwrite_imposed=overwrite_imposed,
        finalization_group=finalization_group
    )
    agreement_data = await agreementV2.build()
    logger.info(f"Created agreement with data: {agreement_data}")
    return agreement_data

async def create_test_data(
    client, 
    prefix:str,
    start_date: str|None = None,
    end_date: str|None = None,
    generate_end_date: bool = True,
    agreement_type: Literal["employee", "managing_director"] = "employee",
    nature_of_work:str|None = None,
    is_flexi:bool = False,
    with_company_car: bool = False,
) -> Dict:
    company_data = await create_company(client, prefix, generate_end_date=generate_end_date)
    company_id = company_data["company_id"]
    service_group_id = company_data["contract_data"]["serviceGroupIds"][f"SG-{company_data["company_ess_reference"]}"]
    person_data = await create_person_for_company(client, company_id, prefix)
    person_id = person_data["person_id"]
    if with_company_car:
        company_car_data = await create_company_car_for_company(client, company_id, prefix)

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
    )

    return {
        "company": company_data,
        "person": person_data,
        "company_car": company_car_data if with_company_car else None,
        "agreement": agreement_data,
    }