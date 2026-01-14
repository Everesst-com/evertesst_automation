from pprint import pprint
import pytest

from resources.utils.date_helpers import get_date
from resources.test_helpers import get_todo_events, find_todo_event
from test_helpers_todos import create_basic_agreement_setup, put_agreement_data


@pytest.mark.asyncio
async def test_structural_employee_agreement_full_time_basic_wage_modification(client):
    """Test basic wage full time validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "basic_wages", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "basicWages": [{
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "fullTimeBasicWage": -1, "wageType": "MONTHLY_WAGE"
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "BasicWagesValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert len(event["validationErrors"]) > 0
    assert "FULL_TIME_BASIC_WAGE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_working_time_days_modification(client):
    """Test working time days validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "working_times", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "workingTimes": [{
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "referenceDate": "1990-01-01", "denominator": 40, "days": []
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "StructuralEmployeeAgreementValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "WORKING_TIME_DAYS" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_target_group_deductions_modification(client):
    """Test target group deduction start date validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "target_group_deductions", {"noRecentSustainableWorkExperienceFlanders": {"startDate": ""}})
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "EmploymentTargetGroupDeductionsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "NO_RECENT_SUSTAINABLE_WORK_EXPERIENCE_FLANDERS_START_DATE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_reimbursement_amount_modification(client):
    """Test reimbursement amount validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "reimbursements", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "reimbursements": [{"amount": -1, "definition": "PENALTIES_REIMBURSEMENT"}]
    }])
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ReimbursementsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "AMOUNT" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_paid_expenses_amount_modification(client):
    """Test paid expenses amount validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "paid_expenses", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "paidExpenses": [{"amount": -1, "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"}]
    }])
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "PaidExpensesValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "AMOUNT" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_payment_information_payment_type_modification(client):
    """Test payment information payment type validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "payment_information", {
        "paymentType": "",
        "companyBankAccount": {"iban": "BE56258083902788", "bic": "KREDBEBB"},
        "personBankAccount": {"iban": "BE56258083902788", "bic": "KREDBEBB"}
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "StructuralEmployeeAgreementValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "PAYMENT_TYPE" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_structural_employee_agreement_non_recurrent_bonuses_definition_modification(client):
    """Test non recurrent result related bonus definition validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "non_recurrent_result_related_bonuses", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "nonRecurrentResultRelatedBonuses": [{"amount": 100, "definition": "", "referenceYear": 2025}]
    }])
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "NonRecurrentResultRelatedBonusesValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "DEFINITION" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_termination_reason_modification(client):
    """Test structural employment period termination reason validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "structural_employment_period", {
        "structuralEmploymentPeriod": {
            "@type": "undefinedStructuralEmploymentPeriod",
            "contractualStartDate": get_date(month=1, day=1),
            "termination": {
                "@type": "structuralEmploymentPeriodTermination",
                "date": get_date(month=1, day=31), "reason": ""
            }
        }
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "StructuralEmployeeAgreementValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "TERMINATION_REASON" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
@pytest.mark.skip(reason="Joint_committee changes not yet supported in test environment")
async def test_structural_employee_agreement_joint_committee_modification(client):
    """Test employment information joint committee validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "employment_information", {
        "natureOfWork": "WHITE_COLLAR", "nssoWorkerCode": "495",
        "nssoEmployerClassCode": "010", "jointCommittee": "336", "retired": False
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "StructuralEmployeeAgreementValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "JOINT_COMMITTEE" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_structural_employee_agreement_imposed_wage_elements_code_modification(client):
    """Test imposed gross wage elements code validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "imposed_gross_wage_elements", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "imposedGrossWageElements": [{
            "code": "", "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "baseAmount": 350, "imposedResult": None, "unitAmount": None, "units": None
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ImposedGrossWageElementsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "CODE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_imposed_wage_advances_amount_modification(client):
    """Test imposed wage advances amount validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "imposed_wage_advances", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "imposedWageAdvances": [{
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""}, "amount": -1
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ImposedWageAdvancesValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "AMOUNT" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_stock_options_value_modification(client):
    """Test financial products stock options value validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "financial_products.stock_options", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "stockOptions": [{
            "calculationDate": get_date(month=1, day=1), "value": -1,
            "taxWithholdingAtSource": 55, "valuatedPercentage": 99.01
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "FinancialProductsValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "STOCK_OPTION_VALUE" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_structural_employee_agreement_commutes_distance_modification(client):
    """Test commutes distance validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "commutes", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "commutes": [{
            "distance": -1, "payoutRate": 100, "frequency": "WORKING_DAYS",
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "rateType": "MONTH", "calculationMethod": "NO_CONVERSION", "transportType": "PRIVATE"
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "CommutesValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "DISTANCE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_bicycle_allowances_distance_modification(client):
    """Test bicycle allowances distance validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "bicycle_allowances", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "bicycleAllowances": [{
            "distance": -1, "period": {"startDate": get_date(month=1, day=1), "endDate": ""}
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "BicycleAllowancesValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "DISTANCE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_activation_allowance_type_modification(client):
    """Test activation allowance type validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "activation_allowance", {"allowance": {"startDate": get_date(month=1, day=1), "type": ""}})
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "ActivationAllowanceValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "TYPE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
@pytest.mark.skip(reason="Feature flag fiscal_exemptions_scientific_research not enabled in test environment")
async def test_structural_employee_agreement_fiscal_exemptions_type_modification(client):
    """Test fiscal exemptions scientific research type validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "fiscal_exemptions_scientific_research", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "fiscalExemptionsScientificResearch": [{
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "exemptionDecimalFraction": 0.5001, "type": ""
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "FiscalExemptionsScientificResearchValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "FISCAL_EXEMPTION_SCIENTIFIC_RESEARCH_TYPE" in event["validationErrors"][0]["valueByKey"]



@pytest.mark.asyncio
async def test_structural_employee_agreement_calendar_work_time_element_code_modification(client):
    """Test calendar work time element code validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "calendar", {
        get_date(month=1, day=1): {"entries": [{"workTimeElementCode": "", "numberOfHours": 8, "newPeriod": False}]}
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "CalendarValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "WORK_TIME_ELEMENT_CODE" in event["validationErrors"][0]["valueByKey"]


@pytest.mark.asyncio
async def test_structural_employee_agreement_fictitious_seniority_dates_modification(client):
    """Test fictitious seniority dates validation error."""
    setup = await create_basic_agreement_setup(client)
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    
    response = await put_agreement_data(client, setup, "fictitious_seniority_dates", {
        "period": {"startDate": "2025-01-01", "endDate": ""},
        "fictitiousSeniorityDates": [{
            "period": {"startDate": "2025-01-01", "endDate": ""}, "date": ""
        }]
    })
    
    assert response.status == 204
    
    todo_events = await get_todo_events(client)
    event = find_todo_event(todo_events, "FictitiousSeniorityDatesValidatedPublicEvent", agreement_reference, id_field="agreementEssReference")
    
    assert event is not None
    assert "DATE" in event["validationErrors"][0]["valueByKey"]