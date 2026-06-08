from typing import Dict, Optional, Literal
import copy
from datetime import datetime
from resources.helpers import fake
from resources.services.employer_employee_service import service as EmployerEmployeeService
from libraries.execution_exception import ExecutionException
import logging
logger = logging.getLogger(__name__)

class CompanyCarV2:
    COMPANY_CAR_TEMPLATE = {
        "licensePlate": "",
        "carbonDioxide": 0,
        "catalogValue": 0.0,
        "fuelType": "",
        "firstRegistrationDate": "",
        "purchaseDate": "",
        "period": {"startDate": "", "endDate": ""},
        "poolCar": False,
        "lightCommercialVehicle": False,
        "fakeHybrid": None,
        "notHybridCo2": None,
        "companyCarEssReference": "",
        "companyEssReference": "",
        "companyId": "",
    }

    ASSIGN_COMPANY_CAR_TEMPLATE = {
        "period": {"startDate": "", "endDate": ""},
        "assignCompanyCars": {},
    }

    def __init__(
        self,
        client,
        company_id: str,
        company_car_ess_reference: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        generate_end_date: bool = True,
        license_plate: Optional[str] = None,
        fuel_type: Optional[
            Literal["DIESEL", "PETROL", "LPG", "CNG", "ELECTRIC", "HYBRID"]
        ] = None,
        carbon_dioxide: Optional[int] = None,
        catalog_value: Optional[float] = None,
        first_registration_date: Optional[str] = None,
        purchase_date: Optional[str] = None,
        pool_car: bool = False,
        light_commercial_vehicle: bool = False,
        fake_hybrid: Optional[bool] = None,
        not_hybrid_co2: Optional[int] = None,
        skip_if_exists: bool = False,
        validate_responses: bool = True,
        is_flexi: bool = False,
    ):
        self.client = client
        self.service = EmployerEmployeeService
        self.faker = fake
        self.company_car_id: Optional[str] = None
        self.overrides: Dict= {}
        self.skip_if_exists = skip_if_exists
        self.was_skipped: bool = False
        self.is_flexi = is_flexi
        self.company_car_ess_reference = company_car_ess_reference
        self.company_id = company_id

        self.start_date = (
            start_date
            or self.faker.date_between(start_date="-2y", end_date="today").isoformat()
        )

        if end_date is not None:
            self.end_date = end_date
        elif generate_end_date:
            self.end_date = self.faker.date_between(
                start_date="today", end_date="+5y"
            ).isoformat()
        else:
            self.end_date = ""

        self.license_plate = (
            license_plate
            or f"{self.faker.random_int(1, 9)}-{self.faker.bothify(text='???').upper()}-{self.faker.random_int(100, 999)}"
        )
        self.fuel_type = fuel_type or self.faker.random_element(
            elements=("DIESEL", "PETROL", "ELECTRIC", "HYBRID")
        )

        if carbon_dioxide is not None:
            self.carbon_dioxide = carbon_dioxide
        else:
            if self.fuel_type == "ELECTRIC":
                self.carbon_dioxide = 0
            elif self.fuel_type == "HYBRID":
                self.carbon_dioxide = self.faker.random_int(min=30, max=80)
            elif self.fuel_type == "DIESEL":
                self.carbon_dioxide = self.faker.random_int(min=90, max=150)
            else:
                self.carbon_dioxide = self.faker.random_int(min=100, max=180)

        self.catalog_value = catalog_value or float(
            self.faker.random_int(min=15000, max=60000)
        )

        self.first_registration_date = (
            first_registration_date
            or self.faker.date_between(start_date="-5y", end_date="-5y").isoformat()
        )

        if purchase_date:
            self.purchase_date = purchase_date
        else:
            first_reg_date = datetime.fromisoformat(self.first_registration_date).date()
            self.purchase_date = self.faker.date_between(
                start_date=first_reg_date, end_date="today"
            ).isoformat()

        self.pool_car = pool_car
        self.light_commercial_vehicle = light_commercial_vehicle
        self.fake_hybrid = fake_hybrid
        self.not_hybrid_co2 = not_hybrid_co2 or (
            self.faker.random_int(min=400, max=600) if fake_hybrid else None
        )
        self.validate_responses = validate_responses

    def with_global_attributes(
        self,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> "CompanyCarV2":
        """Override global attributes."""
        if start_date:
            self.start_date = start_date
        if end_date:
            self.end_date = end_date
        return self

    def with_overrides(
        self, step: str, overrides: Dict
    ) -> "CompanyCarV2":
        """Set field overrides for a specific step."""
        self.overrides[step] = overrides
        return self
    
    def _merge_overrides(self, body: Dict, step: str) -> Dict:
        """Deep merge overrides into the body."""
        if step not in self.overrides:
            return body

        def deep_merge(base: Dict, updates: Dict) -> Dict:
            result = base.copy()
            for key, value in updates.items():
                if (
                    key in result
                    and isinstance(result[key], dict)
                    and isinstance(value, dict)
                ):
                    result[key] = deep_merge(result[key], value)
                else:
                    result[key] = value
            return result

        return deep_merge(body, self.overrides[step])

    async def _check_company_car_exists(self) -> bool:
        """Check if company car already exists."""
        try:
            response = await self.service.test_support.companycars.get(self.client)
            if response.body and isinstance(response.body, list):
                return any(
                    car.get("essReference") == self.company_car_ess_reference
                    for car in response.body
                )
            return False
        except Exception:
            return False

    async def create_company_car(self) -> "CompanyCarV2":
        """Create the company car."""
        if self.skip_if_exists and await self._check_company_car_exists():
            self.was_skipped = True
            response = await self.service.test_support.companycars.get(self.client)
            if response.body and isinstance(response.body, list):
                for car in response.body:
                    if car.get("essReference") == self.company_car_ess_reference:
                        self.company_car_id = car.get("companyCarId")
                        break
            return self

        body = copy.deepcopy(self.COMPANY_CAR_TEMPLATE)

        body["companyCarEssReference"] = self.company_car_ess_reference
        body["licensePlate"] = self.license_plate
        body["carbonDioxide"] = self.carbon_dioxide
        body["catalogValue"] = self.catalog_value
        body["fuelType"] = self.fuel_type
        body["firstRegistrationDate"] = self.first_registration_date
        body["purchaseDate"] = self.purchase_date
        body["period"]["startDate"] = self.start_date
        body["period"]["endDate"] = self.end_date
        body["poolCar"] = self.pool_car
        body["lightCommercialVehicle"] = self.light_commercial_vehicle
        body["fakeHybrid"] = self.fake_hybrid
        body["notHybridCo2"] = self.not_hybrid_co2
        body["companyId"] = self.company_id
        logger.info(f'Creating company car with body: {body}')
        body = self._merge_overrides(body, "company_car")
        response = await self.service.v2.company_cars.post(self.client, body)
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to create company car. Status: {response.status}, Body: {response.body}")
        if response.status == 201:
            car_data = await self.service.test_support.companycars.get(
                self.client, self.company_car_ess_reference
            )
            if car_data.body and isinstance(car_data.body, list):
                for car in car_data.body:
                    if car.get("essReference") == self.company_car_ess_reference:
                        self.company_car_id = car.get("companyCarId")
                        break
        return self

    async def assign_to_agreement(
        self,
        agreement_id: str,
        agreement_type: Literal["employee", "managing_director"] = "employee",
        type_of_wage_calculation: str = "FULL_BENEFIT_IN_KIND",
        monthly_personal_contribution_amount: float = 0,
        usage: str = "MIXED",
        is_flexi: bool = False,
    ) -> Dict:
        """Assign the company car to an agreement."""
        if self.was_skipped:
            return {"status": None, "body": None}

        body = copy.deepcopy(self.ASSIGN_COMPANY_CAR_TEMPLATE)

        body["period"]["startDate"] = self.start_date
        body["period"]["endDate"] = self.end_date
        body["assignCompanyCars"][self.company_car_id] = [
            {
                "period": {"startDate": self.start_date, "endDate": self.end_date},
                "essReference": self.company_car_ess_reference,
                "typeOfWageCalculation": type_of_wage_calculation,
                "monthlyPersonalContributionAmount": monthly_personal_contribution_amount,
                "usage": usage,
            }
        ]
        logger.info(f'Agreement Type: {agreement_type}, Flexi: {is_flexi} and agreement ID: {agreement_id}')
        body = self._merge_overrides(body, "assign_company_car")
        if is_flexi:
            response = await self.service.v2.occasional_employee_agreements.by_id.company_cars.put(
                self.client, agreement_id, body
            )
        elif agreement_type == "employee":
            response = await self.service.v2.structural_employee_agreements.by_id.company_cars.put(
                self.client, agreement_id, body
            )
        else:
            response = await self.service.v2.managing_director_agreements.by_id.company_cars.put(
                self.client, agreement_id, body
            )

        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to assign company car. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    async def build(self,
            agreement_id: str,
            agreement_type: Literal["employee", "managing_director"] = "employee",
            is_flexi: bool = False
        ) -> Dict:
        """Execute all steps and return company car data."""
        await self.create_company_car()
        if agreement_id:
            await self.assign_to_agreement(
                agreement_id=agreement_id,
                agreement_type=agreement_type,
                is_flexi=is_flexi
            )
        return {
            "company_car_id": self.company_car_id,
            "company_car_ess_reference": self.company_car_ess_reference,
            "skipped": self.was_skipped
        }