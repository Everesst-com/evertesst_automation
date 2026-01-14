import pytest

from resources.utils.date_helpers import get_date
from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.test_helpers import get_todo_events, find_todo_event
from test_helpers_todos import create_basic_agreement_setup, put_agreement_data


@pytest.mark.asyncio
async def test_car_license_plate_modification(client):
    """Test company car license plate validation error."""
    setup = await create_basic_agreement_setup(client)
    car_reference = setup["company_car"]["company_car_ess_reference"]
    car_id = setup["company_car"]["company_car_id"]
    
    response = await EmployerEmployeeService.v1.companycars.by_ess_reference.put(
        client, car_reference,
        data={
            "licensePlate": "", "carbonDioxide": 125, "catalogValue": 25000, "fuelType": "DIESEL",
            "firstRegistrationDate": get_date(month=1, day=1), "purchaseDate": get_date(month=1, day=1),
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "poolCar": False, "lightCommercialVehicle": False
        }
    )
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "CompanyCarValidatedPublicEvent", car_id)
    
    assert event is not None
    assert "LICENSE_PLATE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_assigned_car_usage_modification(client):
    """Test assigned company car usage validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    car_reference = setup["company_car"]["company_car_ess_reference"]
    
    response = await put_agreement_data(client, setup, "company_cars", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "assignCompanyCars": {
            f"{car_reference}": [{
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
                "typeOfWageCalculation": "FULL_BENEFIT_IN_KIND",
                "monthlyPersonalContributionAmount": 0,
                "usage": ""
            }]
        }
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "AssignedCompanyCarsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "USAGE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_assigned_car_type_managing_director(client):
    """Test assigned company car type of wage calculation validation error for managing director."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    car_reference = setup["company_car"]["company_car_ess_reference"]
    
    response = await put_agreement_data(client, setup, "company_cars", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "assignCompanyCars": {
            f"{car_reference}": [{
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
                "typeOfWageCalculation": "",
                "monthlyPersonalContributionAmount": 0,
                "usage": "MIXED"
            }]
        }
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "AssignedCompanyCarsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "TYPE_OF_WAGE_CALCULATION" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
@pytest.mark.skip(reason="Feature flag flexi worker not enabled")
async def test_assigned_car_type_flexi(client):
    """Test assigned company car type of wage calculation validation error for flexi worker."""
    setup = await create_basic_agreement_setup(client, is_flexi=True)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    car_reference = setup["company_car"]["company_car_ess_reference"]
    
    response = await put_agreement_data(client, setup, "company_cars", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "assignCompanyCars": {
            f"{car_reference}": [{
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
                "typeOfWageCalculation": "",
                "monthlyPersonalContributionAmount": 0,
                "usage": "MIXED"
            }]
        }
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "AssignedCompanyCarsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "TYPE_OF_WAGE_CALCULATION" in event["validationErrors"][0]["valueByKey"]