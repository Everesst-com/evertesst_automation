import asyncio
import pytest
import secrets

from resources.utils.date_helpers import get_date
from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.test_helpers import get_todo_events, find_todo_event
from test_helpers_todos import create_basic_person


@pytest.mark.asyncio
async def test_person_address_country_code_modification(client):
    """Test person address country code validation error."""
    person = await create_basic_person(client)
    person_id = person["person_id"]
    
    response = await EmployerEmployeeService.v1.persons.by_ess_reference.address.put(
        client, person["person_ess_reference"],
        data={"street": "Dorpsstraat", "houseNumber": "487C", "city": "Leuven", "postalCode": "3000", "countryCode": ""}
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "PersonValidatedPublicEvent", person_id)
    
    assert event is not None
    assert "ADDRESS_COUNTRY_CODE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_person_fiscal_situation_civil_state_modification(client):
    """Test person fiscal situation civil state validation error."""
    person = await create_basic_person(client)
    person_id = person["person_id"]
    
    response = await EmployerEmployeeService.v1.persons.by_ess_reference.fiscal_situations.put(
        client, person["person_ess_reference"],
        data={
            "fiscalSituations": [{
                "period": {"startDate": get_date(month=1, day=1), "endDate": get_date(month=1, day=1)},
                "currentCivilState": "",
                "disabled": False,
                "partner": {"incomeCode": "PROFESSIONAL_INCOME", "disabled": False},
                "dependents": {
                    "dependentChildren": 1, "disabledDependentChildren": 0, "elderlyDependents": 0,
                    "elderlyDisabledDependents": 0, "elderlyDependentsInNeedOfCare": 0,
                    "otherDependents": 0, "otherDisabledDependents": 0
                },
                "youngEmployee": False
            }]
        }
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "PersonValidatedPublicEvent", person_id)
    
    assert event is not None
    assert "CIVIL_STATE" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_person_involuntary_part_time_modification(client):
    """Test person involuntary part time code validation error."""
    person = await create_basic_person(client)
    person_id = person["person_id"]
    
    response = await EmployerEmployeeService.v1.persons.by_ess_reference.involuntary_part_times.put(
        client, person["person_ess_reference"],
        data={
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "involuntaryPartTimes": [{
                "code": "",
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""}
            }]
        }
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "InvoluntaryPartTimesValidatedPublicEvent", person_id, id_field="personId")
    
    assert event is not None
    assert "CODE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_person_fiscal_volunteerism_modification(client):
    """Test person fiscal volunteerism amount validation error."""
    person = await create_basic_person(client)
    person_id = person["person_id"]
    
    response = await EmployerEmployeeService.v1.persons.by_ess_reference.fiscal_volunteerisms.put(
        client, person["person_ess_reference"],
        data={
            "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "fiscalVolunteerisms": [{
                "amount": None,
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""}
            }]
        }
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "FiscalVolunteerismsValidatedPublicEvent", person_id, id_field="personId")
    
    assert event is not None
    assert "AMOUNT" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
@pytest.mark.skip(reason="Feature flag disabled")
async def test_person_belgian_regions_modification(client):
    """Test person Belgian region validation error."""
    person = await create_basic_person(client)
    person_id = person["person_id"]
    
    response = await EmployerEmployeeService.v1.persons.by_ess_reference.belgian_regions.put(
        client, person["person_ess_reference"],
        data={
            "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "belgianRegions": [{
                "region": "",
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""}
            }]
        }
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "BelgianRegionsValidatedPublicEvent", person_id)
    
    assert event is not None
    assert "BELGIAN_REGION" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_person_multiple_modifications(client):
    """Test person with multiple validation errors."""
    person = await create_basic_person(client)
    person_id = person["person_id"]
    
    response = await EmployerEmployeeService.v1.persons.by_ess_reference.fiscal_situations.put(
        client, person["person_ess_reference"],
        data={
            "fiscalSituations": [{
                "period": {"startDate": get_date(month=1, day=1), "endDate": get_date(month=1, day=1)},
                "currentCivilState": "MARRIED",
                "disabled": False,
                "partner": {"incomeCode": "", "disabled": False},
                "dependents": {
                    "dependentChildren": 0, "disabledDependentChildren": 0, "elderlyDependents": 0,
                    "elderlyDisabledDependents": 0, "elderlyDependentsInNeedOfCare": 0,
                    "otherDependents": -1, "otherDisabledDependents": 0
                },
                "youngEmployee": False
            }]
        }
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "PersonValidatedPublicEvent", person_id)
    
    assert event is not None
    error_fields = [list(error["valueByKey"].keys()) for error in event["validationErrors"]]
    error_fields_flat = [key for sublist in error_fields for key in sublist]
    assert "OTHER_DEPENDENTS" in error_fields_flat
    assert "PARTNER_INCOME_CODE" in error_fields_flat