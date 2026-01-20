import secrets
from typing import Dict, Any

from libraries.factory import BuilderFactory
from resources.utils.date_helpers import get_date
from services.employer_employee_service import service as EmployerEmployeeService

async def create_basic_company(client) -> Dict:
    """Create a basic company for TODO testing."""
    start_date = get_date(month=1, day=1)
    random_hash = secrets.token_hex(2)

    factory = BuilderFactory(
        client=client,
        finalization_group="FG_1",
        global_start_date=start_date,
        global_end_date="",
        skip_if_exists=True,
    )

    company = await factory.build_and_track_company(
        company_ess_reference=f"tstodos{random_hash}",
        skip_if_exists=True,
    )
    
    return factory, company


async def create_basic_person(client) -> Dict:
    """Create a basic person for TODO testing."""
    start_date = get_date(month=1, day=1)
    random_hash = secrets.token_hex(2)

    factory = BuilderFactory(
        client=client,
        finalization_group="FG_1",
        global_start_date=start_date,
        global_end_date="",
        skip_if_exists=True,
    )

    company = await factory.build_and_track_company(
        company_ess_reference=f"tstodos{random_hash}",
        skip_if_exists=True,
    )
    
    person = await factory.build_and_track_person(
        company_ess_reference=company["company_ess_reference"],
        person_ess_reference=f"wtstodos{random_hash}",
        skip_if_exists=True,
    )
    
    return factory, person


async def create_basic_agreement_setup(client, agreement_type: str = "employee", is_flexi: bool = False) -> Dict:
    """
    Create a basic agreement setup for TODO testing.
    
    Args:
        client: Test client
        agreement_type: Type of agreement ("employee" or "managing_director")
        is_flexi: Whether this is a flexi worker
        
    Returns:
        Setup dict with agreement and related entities
    """
    start_date = get_date(month=1, day=1)
    agreement_end_date = get_date(month=2, day=31) if is_flexi else ""
    wage_period_end_date = get_date(month=2, day=31)
    random_hash = secrets.token_hex(2)

    factory = BuilderFactory(
        client=client,
        finalization_group="FG_1",
        global_start_date=start_date,
        global_end_date="",
        skip_if_exists=True,
    )

    prefix = "fwtst" if is_flexi else "mdtst" if agreement_type == "managing_director" else "wtst"
    fuel_type = "DIESEL" if agreement_type == "managing_director" else "ELECTRIC"
    
    setup = await factory.create_full_setup(
        company_ess_reference=f"tst{random_hash}",
        person_ess_reference=f"{prefix}{random_hash}",
        agreement_type=agreement_type,
        is_flexi=is_flexi,
        agreement_end_date=agreement_end_date,
        nature_of_work="WHITE_COLLAR",
        with_company_car=True,
        company_car_ess_reference=f"{prefix}{random_hash}-car1",
        fuel_type=fuel_type,
        wage_validation_end_date=wage_period_end_date,
        skip_if_exists=True,
    )
    
    return factory, setup


async def get_agreement_endpoint(setup: Dict, endpoint_path: str):
    """
    Get the correct service endpoint based on agreement type.
    
    Args:
        setup: Agreement setup dict
        endpoint_path: Path to endpoint (e.g., "basic_wages", "working_times")
        
    Returns:
        Endpoint object
    """
    is_flexi = setup["agreement"].get("is_flexi", False)
    agreement_type = setup["agreement"].get("agreement_type", "employee")
    
    if is_flexi:
        service_path = EmployerEmployeeService.v1.occasional_employee_agreements
    elif agreement_type == "managing_director":
        service_path = EmployerEmployeeService.v1.managing_director_agreements
    else:
        service_path = EmployerEmployeeService.v1.structural_employee_agreements
    
    # Handle nested paths like "financial_products.stock_options"
    endpoint_parts = endpoint_path.split('.')
    endpoint = service_path.by_ess_reference
    for part in endpoint_parts:
        endpoint = getattr(endpoint, part)
    
    return endpoint


async def put_agreement_data(client, setup: Dict, endpoint_path: str, data: Dict):
    """
    Helper to PUT data to an agreement endpoint.
    
    Args:
        client: Test client
        setup: Agreement setup dict
        endpoint_path: Path to endpoint (e.g., "basic_wages")
        data: Data to send
        
    Returns:
        Response object
    """
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    endpoint = await get_agreement_endpoint(setup, endpoint_path)
    return await endpoint.put(client, agreement_reference, data=data)


async def post_agreement_data(client, setup: Dict, endpoint_path: str, data: Dict):
    """
    Helper to POST data to an agreement endpoint.

    Args:
        client: Test client
        setup: Agreement setup dict
        endpoint_path: Path to endpoint (e.g., "basic_wages")
        data: Data to send
        
    Returns:
        Response object
    """
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    endpoint = await get_agreement_endpoint(setup, endpoint_path)
    return await endpoint.post(client, agreement_reference, data=data)