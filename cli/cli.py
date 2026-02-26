from cli import __app_name__, __version__
from typing import Optional, Annotated
from pathlib import Path
from functools import wraps

import asyncio
import typer
import logging

logger = logging.getLogger(__name__)

syncify = lambda f: wraps(f)(lambda *args, **kwargs: asyncio.run(f(*args, **kwargs)))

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
    
    async def Init_client(self):
        import resources.robot_client
        client = await resources.robot_client.init_client("test", use_mock=False)
        self.set_client(client)
        logger.info("Client initialized and stored")

app = typer.Typer()
data = CliData()

def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"{__app_name__} v{__version__}")
        raise typer.Exit()

@app.callback()
def main(
    version: Optional[bool] = typer.Option(
        None,
        "--version",
        "-v",
        help="Show the application's version and exit.",
        callback=_version_callback,
        is_eager=True,
    )
) -> None:
    return

@app.command()
def load_config(
    env: str = typer.Option("test", help="Environment to load configuration for (e.g., 'test', 'test2')")
):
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

@app.command()
@syncify
async def Create_company(
    company_name: str = Annotated[str, typer.Argument(max=13, help="Name of the company to create (max 13 characters)")]
):
    from libraries.companyV2 import CompanyV2
    await data.Init_client()
    client = data.get_client()
    
    print(f"Creating company '{company_name}'...")
    logger.info(f"Creating company with name: {company_name}")
    try:
        company = CompanyV2(client, company_name, generate_end_date=False, skip_if_exists=True)
        company_data= await company.build()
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