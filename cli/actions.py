import asyncio
import sys
from pathlib import Path
from functools import wraps

import logging
logger = logging.getLogger(__name__)

class CliData:
    def __init__(self):
        self.client = None
        self.company: dict = {}
            
    def set_client(self, client):
        self.client = client
    
    def get_client(self):
        return self.client
    
    def set_company(self, company_data: dict):
        self.company = company_data
    
    def get_company(self) -> dict:
        return self.company

data = CliData()

def async_to_sync(func):
    """Decorator to convert async function to sync for pymenu_cli"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"🚀 Starting {func.__name__}...")
        try:
            result = asyncio.run(func(*args, **kwargs))
            if result is not None:
                print(f"✅ {func.__name__} completed successfully")
            else:
                # No explicit result returned; treat as normal completion without success message
                pass
            return result
        except KeyboardInterrupt:
            print("\n⚠️ Operation cancelled by user")
            return None
        except Exception as e:
            print(f"❌ Error in {func.__name__}: {str(e)}")
            logger.exception(f"Error in {func.__name__}")
            sys.exit(1)
    return wrapper

@async_to_sync
async def Load_API_Configuration():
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
    
    resources.sync.fetch_and_generate.run_fetch_and_generate(env="test", spec_dir=spec_dir, service_dir=service_dir)

@async_to_sync
async def Init_client():
    import resources.robot_client
    client = await resources.robot_client.init_client("test", use_mock=False)
    data.set_client(client)
    logger.info("Client initialized and stored in CliData")
    print("✅ Client initialized and stored in CliData")

@async_to_sync
async def Create_company():
    client = data.get_client()
    if not client:
        raise RuntimeError("Client not initialized. Please load API configuration and initialize client first.")
    
    from libraries.companyV2 import CompanyV2
    company_name: str = input("Enter company name: ")
    if not company_name:
        print("❌ Company name cannot be empty.")
        return "❌ Company name cannot be empty."
    if len(company_name) > 13:
        print("❌ Company name is too long. Please enter a name under 13 characters.")
        return None
    
    print(f"Creating company '{company_name}'...")
    logger.info(f"Creating company with name: {company_name}")
    try:
        company = CompanyV2(client, company_name)
        company_data= await company.build()
        if company_data:
            print(f"✅ Company '{company_name}' created successfully.")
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

# def run_async(func, *args, **kwargs):
#     asyncio.run(func(*args, **kwargs))

action_map = {
    "Load_API_Configuration": Load_API_Configuration,
    "Init_client": Init_client,
    "Create_company": Create_company
}