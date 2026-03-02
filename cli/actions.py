from pathlib import Path
from functools import wraps
from cli.cli_data import CliData

import secrets
import logging
logger = logging.getLogger(__name__)

def load_config(env: str):
    import resources.sync.fetch_and_generate
    project_root = Path.cwd()
    spec_dir = project_root / "resources" / "services" / "specs"
    # Check if paths exist
    if not spec_dir.exists():
        print(f"❌ Spec directory not found: {spec_dir}")
        return None
    
    service_dir = project_root / "resources" / "services"
    if not service_dir.exists():
        print(f"❌ Service directory not found: {service_dir}")
        return None
    
    resources.sync.fetch_and_generate.run_fetch_and_generate(env=env, spec_dir=spec_dir, service_dir=service_dir)

async def Create_company(data: CliData, company_name:str|None = None):
    from libraries.companyV2 import CompanyV2
    await data.Init_client()
    client = data.get_client()

    company_lib = CompanyV2(client, company_ess_reference=company_name, generate_end_date=False, skip_if_exists=True)
    if not company_name:
        company_name = f"COMP{secrets.token_hex(2)}"
        company_lib.company_ess_reference = company_name
        print(f"Creating company '{company_name}'...")
        logger.info(f"Creating company with name: {company_name}")
        try:
            company_data = await company_lib.build()
            if company_data:
                print(f"✅ Company '{company_data}' created successfully.")
                logger.info(f"Company '{company_name}' created successfully with data: {company_data}")
                data.set_company(company_data)
                return company_data
            else:
                print(f"❌ Failed to create company '{company_name}'. No data returned.")
                return None

        except Exception as e:
            print(f"❌ Error creating company: {str(e)}")
            logger.exception("Error in Create_company")
            return None
    else:
        company_data = await company_lib.get_company_by_ess_reference(company_name)
        if company_data:
            print(f"✅ Company '{company_data}' loaded successfully33.")
            logger.info(f"Company '{company_name}' loaded with data: {company_data}")
            data.set_company(company_data)
            return company_data
        else:
            print(f"❌ Company '{company_name}' does not exist and needs to be created.")
            logger.info(f"Company '{company_name}' does not exist. and needs to be created.")
            return None

async def Create_employee(data: CliData, employee_ess_ref:str|None = None):
    from libraries.personV2 import PersonV2
    company = data.get_company()
    if not company:
        print("❌ No company found. Please create a company first.")
        return None
    
    person_lib = PersonV2(
        data.get_client(),
        company_id=company["company_id"],
        person_ess_reference=employee_ess_ref,
        skip_if_exists=True
    )
    if not employee_ess_ref:
        employee_ess_ref = f"EMP{secrets.token_hex(2)}"
        person_lib.set_person_ess_reference(employee_ess_ref)
        print(f"Creating employee with ESS reference '{employee_ess_ref}'...")
        try: 
            person_data = await person_lib.build()
            logger.info(f"Created person with data: {person_data}")
            print(f"✅ Employee '{person_data}' created successfully.")
            data.set_person(person_data)
            return person_data
        except Exception as e:
            print(f"❌ Error creating person: {str(e)}")
            logger.exception(f"Error creating person: {e}")
            return None 
    else:
        try:
            logger.info(f'Trying to find existing employee with ESS reference: {employee_ess_ref}')
            existing_person = await person_lib.get_person_by_ess_reference(employee_ess_ref)
            if existing_person:
                print(f"✅ Found existing employee with ESS reference: {employee_ess_ref}. Loaded successfully.")
                logger.info(f"Found existing employee with ESS reference: {employee_ess_ref}. Data: {existing_person}")
                data.set_person(existing_person)
                return existing_person
            else:
                print(f"❌ No existing employee found with ESS reference: {employee_ess_ref}. Please create the employee.")
                logger.info(f"No existing employee found with ESS reference: {employee_ess_ref}. Please create the employee.")
        except Exception as e:
            print(f"❌ Error retrieving existing person: {str(e)}")
            logger.exception(f"Error retrieving existing person: {e}")