from pathlib import Path
from cli.cli_data import CliData
import secrets
import logging

logger = logging.getLogger(__name__)

def load_config(data: CliData, env: str):
    import resources.sync.fetch_and_generate
    project_root = Path.cwd()
    spec_dir = project_root / "resources" / "services" / "specs"
    # Check if paths exist
    if not spec_dir.exists():
        data.console.print(f"❌ Spec directory not found: {spec_dir}",style="danger")
        return None
    
    service_dir = project_root / "resources" / "services"
    if not service_dir.exists():
        data.console.print(f"❌ Service directory not found: {service_dir}",style="danger")
        return None
    
    fetched = resources.sync.fetch_and_generate.run_fetch_and_generate(env=env, spec_dir=spec_dir, service_dir=service_dir)
    if fetched:
        data.console.print(f"✅ Successfully fetched and generated clients for environment '{env}'.", style="info")
        logger.info(f"Fetched and generated clients for environment '{env}' with {len(fetched)} specs.")
    else:
        data.console.print(f"⚠️ No specs were fetched or generated for environment '{env}'. Check logs for details.", style="warning")
        logger.warning(f"No specs were fetched or generated for environment '{env}'.")

async def Create_company(data: CliData, company_name:str|None = None):
    from libraries.companyV2 import CompanyV2
    await data.Init_client()
    client = data.get_client()

    company_lib = CompanyV2(client, company_ess_reference=company_name, generate_end_date=False, skip_if_exists=True)
    if not company_name:
        company_name = f"COMP{secrets.token_hex(2)}"
        company_lib.company_ess_reference = company_name
        data.console.print(f"Creating company '{company_name}'...", style="info")
        logger.info(f"Creating company with name: {company_name}")
        try:
            company_data = await company_lib.build()
            if company_data:
                data.console.log(f"✅ Company '{company_data}' created successfully.", style="info")
                logger.info(f"Company '{company_name}' created successfully with data: {company_data}")
                data.set_company(company_data)
                return company_data
            else:
                data.console.log(f"❌ Failed to create company '{company_name}'. No data returned.", style="danger")
                return None

        except Exception as e:
            data.console.print(f"❌ Error creating company: {str(e)}", style="danger")
            logger.exception(f"Error in Create_company: {e}")
            return None
    else:
        company_data = await company_lib.get_company_by_ess_reference(company_name)
        if company_data:
            data.console.log(f"✅ Company '{company_data}' loaded successfully.",style="info")
            logger.info(f"Company '{company_name}' loaded with data: {company_data}")
            data.set_company(company_data)
            return company_data
        else:
            data.console.log(f"❌ Company '{company_name}' does not exist and needs to be created.", style="danger")
            logger.info(f"Company '{company_name}' does not exist. and needs to be created.")
            return None

async def Create_employee(data: CliData, prefix:str):
    from libraries.personV2 import PersonV2
    company = data.get_company()
    if not company:
        data.console.print("❌ No company found. Please create a company first.", style="danger")
        return None
    employee_ess_ref = f"{prefix}{secrets.token_hex(2)}"
    person_lib = PersonV2(
        data.get_client(),
        company_id=company["company_id"],
        person_ess_reference=employee_ess_ref,
        skip_if_exists=True
    )
    data.console.print(f"Creating employee with ESS reference '{employee_ess_ref}'...", style="info")
    try: 
        person_data = await person_lib.build()
        logger.info(f"Created person with data: {person_data}")
        data.console.log(f"✅ Employee '{person_data}' created successfully.", style="info")
        data.set_person(person_data)
        return person_data
    except Exception as e:
        data.console.log(f"❌ Error creating person: {str(e)}", style="danger")
        logger.exception(f"Error creating person: {e}")
        return None 
    
async def create_structural_agreement(data: CliData,
        prefix:str, 
        start_date: str = None, 
        finalization_group: str = None, 
        joint_committee: str = None,
        nature_of_work: str = None):
    if not data.get_company():
        data.console.print("❌ No company found. Please create a company first.",style="danger")
        return None
    if not data.get_person():
        data.console.print("❌ No person found. Please create an employee first.",style="danger")
        return None
    service_group_id = data.get_company().get("service_group_id")
    if not service_group_id:
        data.console.print("❌ No service group found for the company. Cannot create agreement.", style="danger")
        return None
    random_hash = secrets.token_hex(2)
    from libraries.agreementV2 import AgreementV2
    agreement_lib = AgreementV2(
        data.get_client(),
        company_id=data.get_company()["company_id"],
        person_id=data.get_person()["person_id"],
        agreement_ess_reference=f"{prefix}-{random_hash}",
        nature_of_work=nature_of_work or data.nature_of_work,
        service_group_id=service_group_id,
        finalization_group=finalization_group or data.finalization_group,
        joint_committee=joint_committee or None,
        start_date=start_date or data.global_start_date,
        generate_end_date=False,
        skip_if_exists=True
    )
    try: 
        agreement_date =  await agreement_lib.build()
        logger.info(f"Agreement created with date: {agreement_date}")
        data.console.log(f"✅ Agreement created successfully with date: {agreement_date}", style="info")
        data.set_agreement(agreement_date)
        return agreement_date
    except Exception as e:
        data.console.log(f"❌ Error creating agreement: {str(e)}", style="danger")
        logger.exception(f"Error creating agreement: {e}")
        return None
    
async def create_occasional_agreement(data: CliData,
    prefix:str,
    end_date: str,
    start_date: str = None,
    finalization_group: str = None,
    nature_of_work: str = None,
    joint_committee: str = None
):
    if not data.get_company():
        data.console.print("❌ No company found. Please create a company first.",style="danger")
        return None
    if not data.get_person():
        data.console.print("❌ No person found. Please create an employee first.",style="danger")
        return None
    service_group_id = data.get_company().get("service_group_id", style="danger")
    if not service_group_id:
        data.console.print("❌ No service group found for the company. Cannot create agreement.",style="danger")
        return None
    random_hash = secrets.token_hex(2)
    from libraries.agreementV2 import AgreementV2
    agreement_lib = AgreementV2(
        data.get_client(),
        company_id=data.get_company()["company_id"],
        person_id=data.get_person()["person_id"],
        agreement_ess_reference=f"{prefix}-{random_hash}",
        nature_of_work=nature_of_work or data.nature_of_work,
        service_group_id=service_group_id,
        finalization_group=finalization_group or data.finalization_group,
        joint_committee=joint_committee or None,
        start_date=start_date or data.global_start_date,
        end_date=end_date,
        generate_end_date=False,
        skip_if_exists=True
    )
    try: 
        agreement_date =  await agreement_lib.build()
        logger.info(f"Agreement created with date: {agreement_date}")
        data.console.log(f"✅ Agreement created successfully with date: {agreement_date}", style="info")
        data.set_agreement(agreement_date)
        return agreement_date
    except Exception as e:
        data.console.log(f"❌ Error creating agreement: {str(e)}", style="danger")
        logger.exception(f"Error creating agreement: {e}")
        return None
    
async def create_managing_director_agreement(data: CliData, 
        prefix:str,
        start_date: str = None, 
        finalization_group: str = None
    ):
    if not data.get_company():
        data.console.print("❌ No company found. Please create a company first.",style="danger")
        return None
    if not data.get_person():
        data.console.print("❌ No person found. Please create an employee first.",style="danger")
        return None
    service_group_id = data.get_company().get("service_group_id", style="danger")
    if not service_group_id:
        data.console.print("❌ No service group found for the company. Cannot create agreement.",style="danger")
        return None
    random_hash = secrets.token_hex(2)
    from libraries.agreementV2 import AgreementV2
    agreement_lib = AgreementV2(
        data.get_client(),
        company_id=data.get_company()["company_id"],
        person_id=data.get_person()["person_id"],
        agreement_ess_reference=f"{prefix}-{random_hash}",
        nature_of_work="managing_director",
        service_group_id=service_group_id,
        finalization_group=finalization_group or data.finalization_group,
        joint_committee=None,
        start_date=start_date or data.global_start_date,
        end_date=None,
        generate_end_date=False,
        skip_if_exists=True
    )
    try: 
        agreement_date =  await agreement_lib.build()
        logger.info(f"Agreement created with date: {agreement_date}")
        data.console.log(f"✅ Agreement created successfully with date: {agreement_date}", style="info")
        data.set_agreement(agreement_date)
        return agreement_date
    except Exception as e:
        data.console.log(f"❌ Error creating agreement: {str(e)}", style="danger")
        logger.exception(f"Error creating agreement: {e}")
        return None
