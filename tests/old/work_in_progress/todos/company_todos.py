import pytest

from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.test_helpers import get_todo_events, find_todo_event
from test_helpers_todos import create_basic_company


@pytest.mark.asyncio
async def test_company_number_modification(client):
    """Test company number validation error."""
    company = await create_basic_company(client)
    company_id = company["company_id"]
    
    response = await EmployerEmployeeService.v1.companies.by_ess_reference.company_number.put(
        client, company["company_ess_reference"], data={"companyNumber": ""}
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "CompanyValidatedPublicEvent", company_id)
    
    assert event is not None
    assert "COMPANY_NUMBER" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_company_name_modification(client):
    """Test company name validation error."""
    company = await create_basic_company(client)
    company_id = company["company_id"]
    
    response = await EmployerEmployeeService.v1.companies.by_ess_reference.name.put(
        client, company["company_ess_reference"], data={"name": ""}
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "CompanyValidatedPublicEvent", company_id)
    
    assert event is not None
    assert "NAME" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_company_official_language_modification(client):
    """Test company official language validation error."""
    company = await create_basic_company(client)
    company_id = company["company_id"]
    
    response = await EmployerEmployeeService.v1.companies.by_ess_reference.official_language.put(
        client, company["company_ess_reference"], data={"officialLanguage": ""}
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "CompanyValidatedPublicEvent", company_id)
    
    assert event is not None
    assert "OFFICIAL_LANGUAGE" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_company_address_modification(client):
    """Test company address country code validation error."""
    company = await create_basic_company(client)
    company_id = company["company_id"]
    
    response = await EmployerEmployeeService.v1.companies.by_ess_reference.address.put(
        client, company["company_ess_reference"],
        data={"street": "Dorpsstraat", "houseNumber": "487C", "city": "Leuven", "postalCode": "3000", "countryCode": "AA"}
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "CompanyValidatedPublicEvent", company_id)
    
    assert event is not None
    assert "ADDRESS_COUNTRY_CODE" in event["validationErrors"][0]["valueByKey"]