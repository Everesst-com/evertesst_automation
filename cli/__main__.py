import logging
import asyncio
import datetime
import secrets
import inspect
from functools import partial
from cli.cli_data import CliData
from importlib import import_module
from pathlib import Path


# Ensure logs directory exists in the repository root and use a timestamped filename
logs_dir = Path(__file__).resolve().parents[1] / 'logs'
logs_dir.mkdir(parents=True, exist_ok=True)
timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
log_file = logs_dir / f"cli_{timestamp}.log"

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    filename=str(log_file),
    level=logging.INFO
)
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
        company = CompanyV2(client, company_name, generate_end_date=False, skip_if_exists=True)
        company_data = await company.get_company_by_ess_reference(company_name)
        if company_data:
            print(f"✅ Company '{company_data}' loaded successfully33.")
            logger.info(f"Company '{company_name}' loaded with data: {company_data}")
            data.set_company(company_data)
            return company_data
        else:
            print(f"❌ Company '{company_name}' does not exist and needs to be created.")
            logger.info(f"Company '{company_name}' does not exist. and needs to be created.")
            return None

async def Create_employee(data: CliData, prefix:str):
    from libraries.personV2 import PersonV2
    company = data.get_company()
    if not company:
        print("❌ No company found. Please create a company first.")
        return None
    
    employee_ess_ref = f"{prefix}{secrets.token_hex(2)}"
    person_lib = PersonV2(
        data.get_client(),
        company_id=company["company_id"],
        person_ess_reference=employee_ess_ref,
        skip_if_exists=True
    )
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

async def main_menu():
    data = CliData()
    await data.Init_client()
    class Menu:
        def __init__(self, title, options):
            self.title = title
            self.options = options

        async def run(self, is_root=False):
            while True:
                print(f"\n{self.title}:")
                print("0. " + ("Exit" if is_root else "Back"))
                options_list = self.options() if callable(self.options) else self.options
                for opt in options_list:
                    print(f"{opt['key']}. {opt['text']}")
                choice = input("Enter your choice: ")
                if choice == '0':
                    if is_root:
                        print("Exiting.")
                    return

                for opt in options_list:
                    if choice == opt['key']:
                        handler = opt.get('handler')
                        if isinstance(handler, Menu):
                            await handler.run(is_root=False)
                        elif callable(handler):
                            try:
                                result = handler()
                            except TypeError:
                                # handler may be an async function expecting args, call directly
                                result = handler
                            if inspect.isawaitable(result):
                                await result
                        break
                else:
                    print("Invalid choice. Please try again.")

    # Helper wrappers that gather input at call-time and return awaitables
    def load_config_prompt():
        env = input("Enter environment (e.g., 'test', 'test2'): ")
        data.env = env
        return load_config(env)

    def create_company_prompt():
        name = input("Enter company name or leave blank to generate a random name: ")
        return Create_company(data, name)

    def create_employee_prompt():
        employee_name = input("Enter employee name: ")
        print(f"Creating employee with name: {employee_name}")
        return Create_employee(data, employee_name)

    # Build submenus
    agreement_menu = Menu("agreement Menu", [
        {"key": "1", "text": "Create structural agreement", "handler": None},
        {"key": "2", "text": "Create occasional agreement", "handler": None},
        {"key": "3", "text": "Create managing director agreement", "handler": None},
    ])

    employee_menu = Menu("Employee Menu", [
        {"key": "1", "text": "Create employee", "handler": create_employee_prompt},
    ])

    # Root menu options: include Employee menu only after a company exists
    def root_options():
        opts = [
            {"key": "1", "text": "Load Configuration", "handler": load_config_prompt},
            {"key": "2", "text": "Create or load company", "handler": create_company_prompt},
        ]
        if data.get_company():
            opts.append({"key": "3", "text": "Employee menu", "handler": employee_menu})
        if data.get_person():
            #opts.append({"key": "4", "text": f"Agreement menu for {data.get_person()['name']}", "handler": agreement_menu})
            opts = [{"key": "1", "text": f"Agreement menu for {data.get_person()['person_ess_reference']}", "handler": agreement_menu}]
        return opts

    root_menu = Menu("Main Menu", root_options)

    await root_menu.run(is_root=True)

if __name__ == "__main__":
    asyncio.run(main_menu())