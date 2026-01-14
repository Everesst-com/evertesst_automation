import pytest

from resources.utils.date_helpers import get_date
from resources.test_helpers import get_todo_events, find_todo_event
from test_helpers_todos import create_basic_agreement_setup, put_agreement_data


@pytest.mark.asyncio
async def test_managing_director_paid_expenses_definition_modification(client):
    """Test managing director paid expenses definition validation error."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "paid_expenses", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "paidExpenses": [{"amount": 100, "definition": ""}]
    }])
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "PaidExpensesValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "DEFINITION" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_managing_director_imposed_wage_elements_base_amount_modification(client):
    """Test managing director imposed wage elements base amount validation error."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "imposed_gross_wage_elements", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "imposedGrossWageElements": [{
            "code": "0100", "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "baseAmount": -1, "imposedResult": None, "unitAmount": None, "units": None
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ImposedGrossWageElementsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "BASE_AMOUNT" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_managing_director_agreements_financial_products_stock_options_valuated_percentage_modification(client):
    """Test managing director stock options valuated percentage validation error."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "financial_products.stock_options", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "stockOptions": [{
            "calculationDate": get_date(month=1, day=1), "value": 100,
            "taxWithholdingAtSource": 55, "valuatedPercentage": -1
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "FinancialProductsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "STOCK_OPTION_VALUATED_PERCENTAGE" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_managing_director_agreements_imposed_wage_advances_amount_modification(client):
    """Test managing director imposed wage advances amount validation error."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "imposed_wage_advances", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "imposedWageAdvances": [{"period": {"startDate": get_date(month=1, day=1), "endDate": ""}, "amount": -1}]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ImposedWageAdvancesValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "AMOUNT" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_managing_director_agreements_reimbursement_definition_modification(client):
    """Test managing director reimbursement definition validation error."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "reimbursements", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "reimbursements": [{"amount": 100, "definition": ""}]
    }])
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ReimbursementsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "DEFINITION" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_managing_director_agreements_payment_information_person_bank_account_bic_modification(client):
    """Test managing director payment information person bank account BIC validation error."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "payment_information", {
        "paymentType": "BANK_TRANSFER",
        "companyBankAccount": {"iban": "BE56258083902788", "bic": "KREDBEBB"},
        "personBankAccount": {"iban": "BE56258083902788", "bic": ""}
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ManagingDirectorAgreementValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "PERSON_BANK_ACCOUNT_BIC" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_managing_director_agreements_imposed_net_amounts_amount_modification(client):
    """Test managing director imposed net amounts amount validation error."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "imposed_net_amounts", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "imposedNetAmounts": [{"period": {"startDate": get_date(month=1, day=1), "endDate": ""}, "amount": -1}]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ImposedNetAmountsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "AMOUNT" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_managing_director_agreements_imposed_tax_withholdings_amount_modification(client):
    """Test managing director imposed tax withholdings amount validation error."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "imposed_tax_withholdings", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "periodicTaxWithholdings": [{"period": {"startDate": get_date(month=1, day=1), "endDate": ""}, "amount": -1}]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ImposedTaxWithholdingsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "AMOUNT" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_managing_director_agreements_extended_wage_calculation_end_date_modification(client):
    """Test managing director extended wage calculation end date validation error."""
    setup = await create_basic_agreement_setup(client, agreement_type="managing_director")
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "extended_wage_calculation_end_date", {"date": "2100-01-01"})
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ExtendedWageCalculationEndDateValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "EXTENDED_WAGE_CALCULATION_END_DATE" in event["validationErrors"][0]["valueByKey"]