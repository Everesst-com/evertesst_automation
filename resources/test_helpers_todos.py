import logging
import secrets
import json
from typing import Dict, Literal
from libraries.factory import BuilderFactory
from resources.utils.date_helpers import get_date
from resources.services.employer_employee_service import service as EmployerEmployeeService

logger = logging.getLogger(__name__)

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
        company_ess_reference=f"tst{random_hash}",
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
        company_ess_reference=f"tst{random_hash}",
        skip_if_exists=True,
    )

    person = await factory.build_and_track_person(
        company_id=company["company_id"],
        person_ess_reference=f"wtst{random_hash}",
        skip_if_exists=True,
    )

    return factory, person, company

async def create_basic_agreement_setup(
    client,
    agreement_type: Literal["employee", "managing_director", "IBO"] = "employee",
    is_flexi: bool = False
) -> Dict:
    """
    Create a basic agreement setup for TODO testing.
    
    Args:
        client: Test client
        agreement_type: Type of agreement ("employee", "managing_director" or IBO)
        is_flexi: Whether this is a flexi worker
        
    Returns:
        Setup dict with agreement and related entities
    """
    start_date = get_date(month=1, day=1)
    agreement_end_date = get_date(month=2, day=31) if is_flexi or agreement_type == "IBO" else ""
    wage_period_end_date = get_date(month=2, day=31)
    random_hash = secrets.token_hex(2)

    factory = BuilderFactory(
        client=client,
        finalization_group="FG_1",
        global_start_date=start_date,
        global_end_date="",
        skip_if_exists=True,
    )
    prefix = "fltst" if is_flexi else "mdtst" if agreement_type == "managing_director" else "ibtst" if agreement_type == "IBO"  else "wtst"
    fuel_type = "DIESEL" if agreement_type == "managing_director" else "ELECTRIC"
    logger.info(f'Will create agreement setup with Agreement Type: {agreement_type}, Is Flexi: {is_flexi}')
    setup = await factory.create_full_setup(
        company_ess_reference=f"tst{random_hash}",
        person_ess_reference=f"{prefix}{random_hash}",
        agreement_type=agreement_type,
        is_flexi=is_flexi,
        agreement_end_date=agreement_end_date,
        nature_of_work="WHITE_COLLAR",
        with_company_car=False if agreement_type == "IBO" else True,
        company_car_ess_reference=f"{prefix}{random_hash}-car1",
        fuel_type=fuel_type,
        wage_validation_end_date=wage_period_end_date,
        skip_if_exists=True,
    )

    return factory, setup

async def set_incorrect_address_for_employee(client, person_id:str):
    """
    This function will set an incorrect address
    """
    response = await EmployerEmployeeService.v2.persons.by_id.address.put(
        client, person_id,
        data={"street": "Dorpsstraat", "houseNumber": "487C", "city": "Leuven", "postalCode": "3000", "countryCode": ""}
    )
    return response

async def set_incorrect_civil_state_for_employee(client, person_id:str):
    """
    This function will set an incorrect civil state
    """
    response = await EmployerEmployeeService.v2.persons.by_id.fiscal_situations.put(
        client, person_id,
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
    return response

async def set_incorrect_involuntary_part_time_for_employee(client, person_id:str):
    """
    This function will set an incorrect involuntary part time
    """
    response = await EmployerEmployeeService.v2.persons.by_id.involuntary_part_times.put(
        client,person_id,
        data={
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "involuntaryPartTimes": [{
                "code": "",
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""}
            }]
        }
    )
    return response

async def set_incorrect_fiscal_volunteerism_amount_for_employee(client, person_id:str):
    """
    This function will set an incorrect fiscal volunteerism amount for a person
    """
    response = await EmployerEmployeeService.v2.persons.by_id.fiscal_volunteerisms.put(
        client, person_id,
        data={
            "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "fiscalVolunteerisms": [{
                "amount": None,
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""}
            }]
        }
    )
    return response

async def set_incorrect_region_for_employee(client, person_id:str):
    """
    This function will set an incorrect region for a person
    """
    response = await EmployerEmployeeService.v2.persons.by_id.belgian_regions.put(
        client, person_id,
        data={
            "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "belgianRegions": [{
                "region": "",
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""}
            }]
        }
    )
    return response

async def set_incorrect_company_car_license_plate(client, company_car_id:str):
    """
    This will set an incorrect license plate for a given company car
    """
    response = await EmployerEmployeeService.v2.company_cars.by_id.put(
        client, company_car_id,
        data={
            "licensePlate": "", "carbonDioxide": 125, "catalogValue": 25000, "fuelType": "DIESEL",
            "firstRegistrationDate": get_date(month=1, day=1), "purchaseDate": get_date(month=1, day=1),
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "poolCar": False, "lightCommercialVehicle": False
        }
    )
    return response

async def set_negative_values_company_car(client, company_car_id:str):
    """
    This will set an incorrect license plate for a given company car
    """
    response = await EmployerEmployeeService.v2.company_cars.by_id.put(
        client, company_car_id,
        data={
            "licensePlate": "2-GGD-955", "carbonDioxide": -1, "catalogValue": -1, "fuelType": "DIESEL",
            "firstRegistrationDate": get_date(month=1, day=1), "purchaseDate": get_date(month=1, day=1),
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "poolCar": False, "lightCommercialVehicle": False
        }
    )
    return response

async def set_incorrect_car_usage(client, setup:Dict, car_reference:str):
    """
    This will set an incorrect usage
    """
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
    return response

async def set_incorrect_car_usage_for_managing_director(client, setup:Dict, car_reference:str):
    """
    This will set an incorrect usage but for a MD contract
    """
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
    return response

async def assign_company_car_to_flexi_worker(client, setup:Dict, car_reference:str):
    """
    This will assign a company car to an Flexi employee
    """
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
    return response

async def set_incorrect_company_number(client, company_id:str):
    """ This will set an incorrect company number"""
    response = await EmployerEmployeeService.v2.companies.by_id.company_number.put(
        client, company_id, data={"companyNumber": ""}
    )
    return response

async def set_incorrect_country_code_for_company(client, company_id:str):
    """This will set an incorrect country code for a company"""
    response = await EmployerEmployeeService.v2.companies.by_id.address.put(
        client, company_id,
        data={"street": "Dorpsstraat", "houseNumber": "487C", "city": "Leuven", "postalCode": "3000", "countryCode": "AA"}
    )
    return response

async def set_incorrect_company_name(client, company_id:str):
    """This will set an incorrect company name"""
    response = await EmployerEmployeeService.v2.companies.by_id.name.put(
        client, company_id, data={"name": ""}
    )
    return response

async def set_incorrect_language_for_company(client, company_id:str):
    """This will set an incorrect language for a company"""
    response = await EmployerEmployeeService.v2.companies.by_id.official_language.put(
        client, company_id, data={"officialLanguage": ""}
    )
    return response

async def set_incorrect_paid_expenses_for_agreement(client, setup:Dict):
    """This function will set an incorrect paid expenses"""
    response = await put_agreement_data(client, setup, "paid_expenses", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "paidExpenses": [{"amount": 100, "definition": ""}]
    }])
    return response

async def set_incorrect_imposed_wage_element_for_agreement(client, setup:Dict):
    """This function will set an incorrect imposed gross wage base amount"""
    response = await put_agreement_data(client, setup, "imposed_gross_wage_elements", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "imposedGrossWageElements": [{
            "code": "0100", "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "baseAmount": -1, "imposedResult": None, "unitAmount": None, "units": None
        }]
    })
    return response

async def set_incorrect_stock_options_for_agreement(client, setup:Dict):
    """This function will set an incorrect stock options for an agreement"""
    response = await put_agreement_data(client, setup, "financial_products.stock_options", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "stockOptions": [{
            "calculationDate": get_date(month=1, day=1), "value": 100,
            "taxWithholdingAtSource": 55, "valuatedPercentage": -1
        }]
    })
    return response

async def set_incorrect_stock_value_for_agreement(client, setup:Dict):
    """This function will set an incorrect stock value for an agreement"""
    response = await put_agreement_data(client, setup, "financial_products.stock_options",
        {
        "stockOptionsByPeriod": [
            {
                "period": {
                    "startDate": get_date(month=1, day=1),
                    "endDate": ""
                },
                "stockOptions": [
                    {
                        "value": -1,
                        "taxWithholdingAtSource": 55,
                        "valuatedPercentage": 99.01,
                        "definition": ""
                    }
                ]
            }
        ]
        }
    )
    return response

async def set_incorrect_imposed_wage_amount_for_agreement(client, setup:Dict):
    """This function will set an incorrect imposed wage advances amount"""
    response = await put_agreement_data(client, setup, "imposed_wage_advances", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "imposedWageAdvances": [{"period": {"startDate": get_date(month=1, day=1), "endDate": ""}, "amount": -1}]
    })
    return response

async def set_incorrect_reimbursement_definition_for_agreement(client, setup:Dict):
    """This function will set an in correct reimbursement definition for an agreement"""
    response = await put_agreement_data(client, setup, "reimbursements", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "reimbursements": [{"amount": 100, "definition": ""}]
    }])
    return response

async def set_incorrect_payment_information_for_agreement(client, setup:Dict):
    """This function will set an incorrect payment information for an agreement"""
    response = await put_agreement_data(client, setup, "payment_information", {
        "paymentType": "BANK_TRANSFER",
        "companyBankAccount": {"iban": "BE56258083902788", "bic": "KREDBEBB"},
        "personBankAccount": {"iban": "BE56258083902788", "bic": ""}
    })
    return response

async def set_incorrect_imposed_net_amount_for_agreement(client, setup:Dict):
    """This function will set an incorrect imposed net amount for agreement"""
    response = await put_agreement_data(client, setup, "imposed_net_amounts", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "imposedNetAmounts": [{"period": {"startDate": get_date(month=1, day=1), "endDate": ""}, "amount": -1}]
    })
    return response

async def set_incorrect_tax_withholding_for_agreement(client, setup:Dict):
    """This function will set an incorrect tax withholdings amount for agreement"""
    response = await put_agreement_data(client, setup, "imposed_tax_withholdings", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "periodicTaxWithholdings": [{"period": {"startDate": get_date(month=1, day=1), "endDate": ""}, "amount": -1}]
    })
    return response

async def set_incorrect_extended_wage_calculation_end_for_agreement(client, setup:Dict):
    """This function will set an incorrect extended wage calculation end date for an agreement""" 
    response = await put_agreement_data(client, setup, "extended_wage_calculation_end_date", {"date": "2100-01-01"})
    return response

async def set_incorrect_basic_wage_for_agreement(client, setup:Dict, basic_wage:int = None):
    """This function will set an incorrect basic wage for an agreement"""
    response = await put_agreement_data(client, setup, "basic_wages", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "basicWages": [{
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "fullTimeBasicWage": basic_wage, "wageType": "MONTHLY_WAGE"
        }]
    })
    return response

async def set_incorrect_working_times_for_agreement(client, setup:Dict):
    """This function will set an incorrect working time schedule for an agreement"""
    response = await put_agreement_data(client, setup, "working_times", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "workingTimes": [{
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "referenceDate": "1990-01-01", "denominator": 40, "days": []
        }]
    })
    return response

async def set_incorrect_reimbursement_amount_for_agreement(client, setup:Dict):
    """This function will set an incorrect reimbursements amount for an agreement"""
    response = await put_agreement_data(client, setup, "reimbursements", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "reimbursements": [{"amount": -1, "definition": "PENALTIES_REIMBURSEMENT"}]
    }])
    return response

async def set_incorrect_paid_expenses_amount_for_agreement(client, setup:Dict):
    """This function will set an incorrect paid expenses amount for an agreement"""
    response = await put_agreement_data(client, setup, "paid_expenses", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "paidExpenses": [{"amount": -1, "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"}]
    }])
    return response

async def set_incorrect_payment_type_for_agreement(client, setup:Dict):
    """This function will set an incorrect payment type for an agreement"""
    response = await put_agreement_data(client, setup, "payment_information", {
        "paymentType": "",
        "companyBankAccount": {"iban": "BE56258083902788", "bic": "KREDBEBB"},
        "personBankAccount": {"iban": "BE56258083902788", "bic": "KREDBEBB"}
    })
    return response

async def set_non_recurrent_definition_for_agreement(client, setup:Dict):
    """This function will set an incorrect nonRecurrentResultRelatedBonuses definition for an agreement"""
    response = await put_agreement_data(client, setup, "non_recurrent_result_related_bonuses", [{
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "nonRecurrentResultRelatedBonuses": [{"amount": 100, "definition": "", "referenceYear": 2025}]
    }])
    return response

async def set_multiple_errors_for_employee(client, person_id:str):
    """This function will set multiple incorrect settings for a person"""
    response = await EmployerEmployeeService.v2.persons.by_id.fiscal_situations.put(
        client, person_id,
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
    return response

async def set_incorrect_termination_reason_for_occasional_agreement(client, setup:Dict):
    """This function will set an incorrect termination reason for an agreement"""
    response = await put_agreement_data(client, setup, "employment_periods", {
        "structuralEmploymentPeriod": {
            "@type": "undefinedStructuralEmploymentPeriod",
            "contractualStartDate": get_date(month=1, day=1),
            "termination": {"@type": "structuralEmploymentPeriodTermination", "date": get_date(month=1, day=31), "reason": ""}
        }
    })
    return response

async def set_incorrect_joint_committee_for_structural_agreement(client, setup:Dict, jointCommittee:str|None = None):
    """This function will set an incorrect joint committee for a structural agreement"""
    response = await put_agreement_data(client, setup, "employment_information", {
        "natureOfWork": "WHITE_COLLAR", "nssoWorkerCode": "495",
        "nssoEmployerClassCode": "010", "jointCommittee": jointCommittee, "retired": False,
        "salesRepresentative": False
    })
    return response

async def set_incorrect_joint_committee_for_IBO_agreement(client, setup:Dict, jointCommittee:str|None = None):
    """This function will set an incorrect joint committee for a IBO agreement"""
    response = await put_agreement_data(client, setup, "employment_information", {
        "natureOfWork": "WHITE_COLLAR", "nssoWorkerCode": "495",
        "nssoEmployerClassCode": "010", "jointCommittee": jointCommittee, "retired": False
    })
    return response

async def set_incorrect_imposed_gross_wage_for_agreement(client, setup:Dict):
    """This function wil set an incorrect imposed gross wage code for an agreement"""
    response = await put_agreement_data(client, setup, "imposed_gross_wage_elements", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "imposedGrossWageElements": [{
            "code": "", "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "baseAmount": 350, "imposedResult": None, "unitAmount": None, "units": None
        }]
    })
    return response

async def set_incorrect_distance_configuration_for_agreement(client, setup:Dict):
    """This function will set an incorrect commute distance"""
    response = await put_agreement_data(client, setup, "commutes", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "commutes": [{
            "distance": -1, "payoutRate": 100, "frequency": "WORKING_DAYS",
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "rateType": "MONTH", "calculationMethod": "NO_CONVERSION", "transportType": "PRIVATE"
        }]
    })
    return response

async def set_incorrect_bicycle_allowance_configuration_for_agreement(client, setup:Dict):
    """This function will set an incorrect bicycleAllowances distance for an agreement"""
    response = await put_agreement_data(client, setup, "bicycle_allowances", {
        "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "bicycleAllowances": [{"distance": -1, "period": {"startDate": get_date(month=1, day=1), "endDate": ""}}]
    })
    return response

async def set_incorrect_fiscal_exemption_configuration_for_agreement(client, setup:Dict):
    """This function will set an incorrect fiscal exemptions scientific research type"""
    response = await put_agreement_data(client, setup, "fiscal_exemptions_scientific_research", {
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "fiscalExemptionsScientificResearch": [{
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "exemptionDecimalFraction": 0.5001, "type": ""
        }]
    })
    return response

async def set_incorrect_work_time_element_configuration_for_agreement(client, setup:Dict):
    """This function will set an incorrect work time element code for an agreement"""
    response = await put_agreement_data(client, setup, "calendar", {
        get_date(month=1, day=1): {"entries": [{"workTimeElementCode": "", "numberOfHours": 8, "newPeriod": False}]}
    })
    return response

async def set_incorrect_seniority_date_for_agreement(client, setup:Dict):
    """This function will set an incorrect seniority date for an agreement"""
    response = await put_agreement_data(client, setup, "fictitious_seniority_dates", {
        "period": {"startDate": "2025-01-01", "endDate": ""},
        "fictitiousSeniorityDates": [{"period": {"startDate": "2025-01-01", "endDate": ""}, "date": ""}]
    })
    return response

async def set_incorrect_target_group_deduction_for_agreement(client, setup:Dict):
    """This function will set an incorrect target group deduction"""
    response = await put_agreement_data(client, setup, "target_group_deductions",
        {
            "noRecentSustainableWorkExperienceFlanders": {"startDate": ""}
        }
    )
    return response

async def set_incorrect_termination_reason_for_agreement(client, setup:Dict):
    """This function will set an incorrect termination reason for agreement"""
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
    return response

async def set_incorrect_termination_reason_for_ibo(client, setup: Dict):
    """This will set an incorrect termination reason for the IBO agreement"""
    response = await put_agreement_data(client, setup, "individual_vocational_training_defined_employment_period", {
        "individualVocationalTrainingDefinedEmploymentPeriod": {
            "termination": {
                "@type": "contractualPeriodTermination"
            }
        }
    })
    return response

async def set_incorrect_allowance_type_for_agreement(client, setup:Dict):
    """This function will set an incorrect allowance type for an agreement"""
    response = await put_agreement_data(client, setup,
        "activation_allowance", {"allowance": {"startDate": get_date(month=1, day=1), "type": ""}})
    return response

async def set_incorrect_wage_and_performance_configuration_for_agreement(client, setup:Dict):
    """This function will set an incorrect calculatedWageElements code"""
    response = await post_agreement_data(client, setup, "transferred_wages_and_performances", {
        "calculatedWageElementsByPeriod": [
            {
                "period": {
                    "startDate": "2024-12-01",
                    "endDate": "2024-12-31"
                },
                "calculatedWageElements": [
                    {
                        "code": "",
                        "amount": 2100,
                        "units": 20,
                        "amountBasedOnEmploymentFraction": 9700
                    }
                ]
            }
        ],
        "basicWagePartsByPeriod": [
        ],
        "calculatedPerformancesByDay": {
        },
        "baremicTaxableWagesByPeriods": [
        ],
        "workBonusesByPeriod": [
        ]
    })
    return response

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
    logger.info(f'Agreement Type: {agreement_type}, Is Flexi: {is_flexi}')
    if is_flexi:
        service_path = EmployerEmployeeService.v2.occasional_employee_agreements
    elif agreement_type.upper() == "MANAGING_DIRECTOR":
        service_path = EmployerEmployeeService.v2.managing_director_agreements
    elif agreement_type == "IBO":
        service_path = EmployerEmployeeService.v2.individual_vocational_training_agreements
    else:
        service_path = EmployerEmployeeService.v2.structural_employee_agreements

    # Handle nested paths like "financial_products.stock_options"
    endpoint_parts = endpoint_path.split('.')
    endpoint = service_path.by_id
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
    agreement_reference = setup["agreement"]["agreement_id"]
    endpoint = await get_agreement_endpoint(setup, endpoint_path)
    logger.info(f'will use the endpoint: {endpoint}')
    logger.info(f'will use the following payload: {json.dumps(data)}')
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
    agreement_reference = setup["agreement"]["agreement_id"]
    endpoint = await get_agreement_endpoint(setup, endpoint_path)
    return await endpoint.post(client, agreement_reference, data=data)
