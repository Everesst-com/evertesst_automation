import pytest
from src.services.employer_employee_service import service


@pytest.fixture
async def setup_company(api_client):
    """Setup: Create a company."""
    company_data = {
        "essReference": "COMPANY_TEST_PUT_1",
        "paymentReference": "ACERTANET COMPANY_TEST_PUT_1",
        "name": "Test Company",
        "companyNumber": "0364256378",
        "officialLanguage": "NL",
        "address": {
            "street": "Test Street",
            "houseNumber": "1",
            "city": "Test City",
            "postalCode": 1000,
            "countryCode": "BE"
        },
        "fiscalInformation": {
            "fiscalReference": "COMPANY_TEST_PUT_1",
            "fiscalPeriodicity": [],
            "fiscalExemptionRights": {}
        },
        "everesstStartDate": "2023-01-01"
    }
    await service.v1.companies.post(api_client, data=company_data)
    return "COMPANY_TEST_PUT_1"


@pytest.fixture
async def setup_person(api_client, setup_company):
    """Setup: Create a person."""
    person_data = {
        "personName": {"firstName": "Test", "lastName": "Person"},
        "birthDate": "1990-01-01",
        "essReference": "PERSON_TEST_PUT_1",
        "companyEssReference": setup_company,
        "ssin": 90010112345,
        "languages": {"officialLanguage": "NL", "usedLanguage": "NL"},
        "fiscalSituations": [],
        "address": {
            "street": "Test Street",
            "houseNumber": "1",
            "city": "Test City",
            "postalCode": 1000,
            "countryCode": "BE"
        },
        "settlementsBehaviour": {
            "netAmountToRecoverEnabled": True,
            "netDirectCompensationEnabled": True
        }
    }
    await service.v1.persons.post(api_client, data=person_data)
    return "PERSON_TEST_PUT_1"


@pytest.fixture
async def setup_contract(api_client, setup_company):
    """Setup: Create a contract with service group."""
    contract_data = {
        "companyEssReference": setup_company,
        "essReference": "CONTRACT_TEST_PUT_1",
        "contractPeriod": {"startDate": "2023-01-01"},
        "serviceGroups": [{
            "essReference": "SERVICE_GROUP_TEST_PUT_1",
            "wageCalculationServicePeriod": {"startDate": "2023-01-01"}
        }]
    }
    await service.v1.contracts.post(api_client, data=contract_data)
    return "CONTRACT_TEST_PUT_1", "SERVICE_GROUP_TEST_PUT_1"


@pytest.fixture
async def setup_structural_employee_agreement(api_client, setup_person, setup_contract):
    """Setup: Create a structural employee agreement."""
    _, service_group = setup_contract
    agreement_data = {
        "structuralEmployeeAgreementEssReference": "SEA_TEST_PUT_1",
        "essAgreement": "AGREEMENT_TEST_PUT_1",
        "personEssReference": setup_person,
        "serviceGroupEssReference": service_group,
        "structuralEmploymentPeriod": {
            "@type": "UndefinedStructuralEmploymentPeriodRestTO",
            "contractualStartDate": "2025-01-01"
        },
        "payFrequency": "MONTH",
        "establishmentUnits": [{
            "period": {"startDate": "2025-01-01"},
            "establishmentUnitNumber": 2588094909,
            "region": "FLANDERS"
        }],
        "paymentInformation": {
            "paymentType": "BANK_TRANSFER",
            "companyBankAccount": {"iban": "BE56258083902788", "bic": "KREDBEBB"}
        },
        "finalizationGroup": "FG_1",
        "skipGuaranteedWageConditions": True,
        "workingTimes": [{
            "period": {"startDate": "2025-01-01"},
            "referenceDate": "1990-01-01",
            "denominator": 40.0,
            "days": [{"dayNumber": 1, "employmentHours": 8.0}, {"dayNumber": 2, "employmentHours": 8.0},
                     {"dayNumber": 3, "employmentHours": 8.0}, {"dayNumber": 4, "employmentHours": 8.0},
                     {"dayNumber": 5, "employmentHours": 8.0}, {"dayNumber": 6, "employmentHours": 0.0},
                     {"dayNumber": 7, "employmentHours": 0.0}]
        }],
        "employmentInformation": {
            "natureOfWork": "WHITE_COLLAR",
            "nssoWorkerCode": 495,
            "nssoEmployerClassCode": "010",
            "jointCommittee": 200,
            "retired": False,
            "nssoRiskClasses": [{"period": {"startDate": "2025-01-01"}, "code": 4}]
        }
    }
    await service.v1.structural_employee_agreements.post(api_client, data=agreement_data)
    return "SEA_TEST_PUT_1"


@pytest.fixture
async def setup_managing_director_agreement(api_client, setup_person, setup_contract):
    """Setup: Create a managing director agreement."""
    _, service_group = setup_contract
    agreement_data = {
        "managingDirectorAgreementEssReference": "MDA_TEST_PUT_1",
        "personEssReference": setup_person,
        "serviceGroupEssReference": service_group,
        "essAgreement": "MDA_AGREEMENT_TEST_PUT_1",
        "managingDirectorAgreementPeriod": {"startDate": "2025-01-01"},
        "paymentInformation": {
            "paymentType": "BANK_TRANSFER",
            "companyBankAccount": {"iban": "BE56258083902788", "bic": "KREDBEBB"}
        },
        "finalizationGroup": "FG_1"
    }
    await service.v1.managing_director_agreements.post(api_client, data=agreement_data)
    return "MDA_TEST_PUT_1"


@pytest.fixture
async def setup_debt_file(api_client, setup_person):
    """Setup: Create a debt file."""
    debt_file_data = {
        "personEssReference": setup_person,
        "essReference": "DEBT_FILE_TEST_PUT_1"
    }
    await service.v1.debt_files.post(api_client, data=debt_file_data)
    return "DEBT_FILE_TEST_PUT_1"


class TestStructuralEmployeeAgreementPutEndpoints:
    """Test PUT endpoints for structural employee agreements."""

    @pytest.mark.asyncio
    async def test_register_working_times_positive(self, api_client, setup_structural_employee_agreement):
        """Test registering working times - positive case (204)."""
        data = {
            "period": {"startDate": "2025-01-01"},
            "workingTimes": [{
                "period": {"startDate": "2025-01-01"},
                "referenceDate": "1990-01-01",
                "denominator": 40.0,
                "days": [{"dayNumber": 1, "employmentHours": 8.0}, {"dayNumber": 2, "employmentHours": 8.0},
                         {"dayNumber": 3, "employmentHours": 4.0}, {"dayNumber": 4, "employmentHours": 8.0},
                         {"dayNumber": 5, "employmentHours": 8.0}, {"dayNumber": 6, "employmentHours": 0.0},
                         {"dayNumber": 7, "employmentHours": 0.0}]
            }]
        }
        
        response = await service.v1.structural_employee_agreements.by_ess_reference.working_times.put(
            api_client, setup_structural_employee_agreement, data=data
        )
        
        assert response is None  # 204 returns None

    @pytest.mark.asyncio
    async def test_register_working_times_negative(self, api_client):
        """Test registering working times - negative case (404)."""
        data = {"period": {"startDate": "2025-01-01"}, "workingTimes": []}
        
        with pytest.raises(Exception):  # Expect HTTP error for non-existent resource
            await service.v1.structural_employee_agreements.by_ess_reference.working_times.put(
                api_client, "NON_EXISTENT_REF", data=data
            )

    @pytest.mark.asyncio
    async def test_change_structural_employment_period_positive(self, api_client, setup_structural_employee_agreement):
        """Test changing structural employment period - positive case (204)."""
        data = {
            "structuralEmploymentPeriod": {
                "@type": "DefinedStructuralEmploymentPeriodRestTO",
                "contractualStartDate": "2025-01-01",
                "contractualEndDate": "2025-01-31",
                "termination": {"@type": "ContractualPeriodTerminationRestTO"}
            }
        }
        
        response = await service.v1.structural_employee_agreements.by_ess_reference.structural_employment_period.put(
            api_client, setup_structural_employee_agreement, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_change_seniority_date_positive(self, api_client, setup_structural_employee_agreement):
        """Test changing seniority date - positive case (204)."""
        data = {"seniorityDate": "2019-01-01"}
        
        response = await service.v1.structural_employee_agreements.by_ess_reference.seniority_date.put(
            api_client, setup_structural_employee_agreement, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_register_reimbursements_positive(self, api_client, setup_structural_employee_agreement):
        """Test registering reimbursements - positive case (204)."""
        data = {
            "period": {"startDate": "2025-01-01"},
            "reimbursements": [{
                "period": {"startDate": "2025-01-01"},
                "reimbursements": [{"amount": 100.0, "definition": "EXPENSE_REIMBURSEMENT"}]
            }]
        }
        
        response = await service.v1.structural_employee_agreements.by_ess_reference.reimbursements.put(
            api_client, setup_structural_employee_agreement, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_change_payment_information_positive(self, api_client, setup_structural_employee_agreement):
        """Test changing payment information - positive case (204)."""
        data = {
            "paymentType": "BANK_TRANSFER",
            "companyBankAccount": {"iban": "BE12345678901234", "bic": "TESTBEBB"}
        }
        
        response = await service.v1.structural_employee_agreements.by_ess_reference.payment_information.put(
            api_client, setup_structural_employee_agreement, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_assign_company_cars_positive(self, api_client, setup_structural_employee_agreement):
        """Test assigning company cars - positive case (204)."""
        data = {
            "period": {"startDate": "2025-01-01"},
            "assignCompanyCars": [{
                "period": {"startDate": "2025-01-01"},
                "typeOfWageCalculation": "MIXED_BENEFIT_IN_KIND_AND_PERSONAL_CONTRIBUTION",
                "usage": "COMPANY_CAR_1"
            }]
        }
        
        response = await service.v1.structural_employee_agreements.by_ess_reference.company_cars.put(
            api_client, setup_structural_employee_agreement, data=data
        )
        
        assert response is None


class TestPersonPutEndpoints:
    """Test PUT endpoints for persons."""

    @pytest.mark.asyncio
    async def test_change_ssin_positive(self, api_client, setup_person):
        """Test changing SSIN - positive case (204)."""
        data = {"ssin": 90010198765}
        
        response = await service.v1.persons.by_ess_reference.ssin.put(
            api_client, setup_person, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_change_ssin_negative(self, api_client):
        """Test changing SSIN - negative case (404)."""
        data = {"ssin": 90010198765}
        
        with pytest.raises(Exception):
            await service.v1.persons.by_ess_reference.ssin.put(
                api_client, "NON_EXISTENT_PERSON", data=data
            )

    @pytest.mark.asyncio
    async def test_change_name_positive(self, api_client, setup_person):
        """Test changing name - positive case (204)."""
        data = {"firstName": "Updated", "lastName": "Name"}
        
        response = await service.v1.persons.by_ess_reference.name.put(
            api_client, setup_person, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_change_address_positive(self, api_client, setup_person):
        """Test changing address - positive case (204)."""
        data = {
            "street": "New Street",
            "houseNumber": "99",
            "city": "New City",
            "postalCode": 2000,
            "countryCode": "BE"
        }
        
        response = await service.v1.persons.by_ess_reference.address.put(
            api_client, setup_person, data=data
        )
        
        assert response is None


class TestManagingDirectorAgreementPutEndpoints:
    """Test PUT endpoints for managing director agreements."""

    @pytest.mark.asyncio
    async def test_change_payment_information_positive(self, api_client, setup_managing_director_agreement):
        """Test changing payment information - positive case (204)."""
        data = {
            "paymentType": "BANK_TRANSFER",
            "companyBankAccount": {"iban": "BE98765432109876", "bic": "NEWBEBB"}
        }
        
        response = await service.v1.managing_director_agreements.by_ess_reference.payment_information.put(
            api_client, setup_managing_director_agreement, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_change_payment_information_negative(self, api_client):
        """Test changing payment information - negative case (404)."""
        data = {"paymentType": "BANK_TRANSFER"}
        
        with pytest.raises(Exception):
            await service.v1.managing_director_agreements.by_ess_reference.payment_information.put(
                api_client, "NON_EXISTENT_MDA", data=data
            )

    @pytest.mark.asyncio
    async def test_impose_tax_withholdings_positive(self, api_client, setup_managing_director_agreement):
        """Test imposing tax withholdings - positive case (204)."""
        data = {
            "impactedPeriod": {"startDate": "2025-01-01"},
            "periodicTaxWithholdings": [{"period": {"startDate": "2025-01-01"}, "amount": 500.0}],
            "nonPeriodicTaxWithholdings": []
        }
        
        response = await service.v1.managing_director_agreements.by_ess_reference.imposed_tax_withholdings.put(
            api_client, setup_managing_director_agreement, data=data
        )
        
        assert response is None


class TestDebtFilePutEndpoints:
    """Test PUT endpoints for debt files."""

    @pytest.mark.asyncio
    async def test_change_number_of_dependent_children_positive(self, api_client, setup_debt_file):
        """Test changing number of dependent children - positive case (204)."""
        data = {
            "impactedPeriod": {"startDate": "2025-01-01"},
            "numberOfDependentChildren": [{"period": {"startDate": "2025-01-01"}, "value": 2}]
        }
        
        response = await service.v1.debt_files.by_debt_file_ess_reference.number_of_dependent_children.put(
            api_client, setup_debt_file, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_change_number_of_dependent_children_negative(self, api_client):
        """Test changing number of dependent children - negative case (404)."""
        data = {"impactedPeriod": {"startDate": "2025-01-01"}, "numberOfDependentChildren": []}
        
        with pytest.raises(Exception):
            await service.v1.debt_files.by_debt_file_ess_reference.number_of_dependent_children.put(
                api_client, "NON_EXISTENT_DEBT_FILE", data=data
            )


class TestCompanyPutEndpoints:
    """Test PUT endpoints for companies."""

    @pytest.mark.asyncio
    async def test_change_company_name_positive(self, api_client, setup_company):
        """Test changing company name - positive case (204)."""
        data = {"name": "Updated Company Name"}
        
        response = await service.v1.companies.by_ess_reference.name.put(
            api_client, setup_company, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_change_company_name_negative(self, api_client):
        """Test changing company name - negative case (404)."""
        data = {"name": "Updated Company Name"}
        
        with pytest.raises(Exception):
            await service.v1.companies.by_ess_reference.name.put(
                api_client, "NON_EXISTENT_COMPANY", data=data
            )

    @pytest.mark.asyncio
    async def test_change_company_address_positive(self, api_client, setup_company):
        """Test changing company address - positive case (204)."""
        data = {
            "street": "Company Street",
            "houseNumber": "123",
            "city": "Company City",
            "postalCode": 3000,
            "countryCode": "BE"
        }
        
        response = await service.v1.companies.by_ess_reference.address.put(
            api_client, setup_company, data=data
        )
        
        assert response is None


class TestContractPutEndpoints:
    """Test PUT endpoints for contracts."""

    @pytest.mark.asyncio
    async def test_change_contract_end_date_positive(self, api_client, setup_contract):
        """Test changing contract end date - positive case (204)."""
        contract_ref, _ = setup_contract
        data = {"endDate": "2025-12-31"}
        
        response = await service.v1.contracts.by_contract_ess_reference.end_date.put(
            api_client, contract_ref, data=data
        )
        
        assert response is None

    @pytest.mark.asyncio
    async def test_change_contract_end_date_negative(self, api_client):
        """Test changing contract end date - negative case (404)."""
        data = {"endDate": "2025-12-31"}
        
        with pytest.raises(Exception):
            await service.v1.contracts.by_contract_ess_reference.end_date.put(
                api_client, "NON_EXISTENT_CONTRACT", data=data
            )
