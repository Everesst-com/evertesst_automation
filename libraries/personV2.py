import logging
import copy
from typing import Dict, Optional, Literal, List
import httpx
from resources.helpers import fake
from resources.services.employer_employee_service import service as EmployerEmployeeService
from libraries.utils import calculate_global_period
from libraries.execution_exception import ExecutionException

logger = logging.getLogger(__name__)

class PersonV2:
    PERSON_ALONE_TEMPLATE = {
        "address": {
            "city": "",
            "countryCode": "BE",
            "houseNumber": "",
            "postalCode": "",
            "street": "",
        },
        "personName": {"firstName": "", "lastName": ""},
        "birthDate": "",
        "essReference": "",
        "ssin": "",
        "languages": {"officialLanguage": "", "usedLanguage": ""},
        "fiscalSituations": [
            {
                "period": {},
                "currentCivilState": "",
                "disabled": False,
                "dependents": {
                    "dependentChildren": 0,
                    "disabledDependentChildren": 0,
                    "elderlyDependents": 0,
                    "elderlyDisabledDependents": 0,
                    "elderlyDependentsInNeedOfCare": 0,
                    "otherDependents": 0,
                    "otherDisabledDependents": 0,
                },
                "youngEmployee": False,
            }
        ],
        "settlementsBehaviour": {
            "netAmountToRecoverEnabled": False,
            "netDirectCompensationEnabled": False
        },
        "companyId":""
    }

    PERSON_PARTNER_TEMPLATE = {
        "address": {
            "city": "",
            "countryCode": "BE",
            "houseNumber": "",
            "postalCode": "",
            "street": "",
        },
        "personName": {"firstName": "", "lastName": ""},
        "birthDate": "",
        "essReference": "",
        "ssin": "",
        "languages": {"officialLanguage": "", "usedLanguage": ""},
        "fiscalSituations": [
            {
                "period": {},
                "currentCivilState": "",
                "disabled": False,
                "partner": {"incomeCode": "PROFESSIONAL_INCOME", "disabled": False},
                "dependents": {
                    "dependentChildren": 0,
                    "disabledDependentChildren": 0,
                    "elderlyDependents": 0,
                    "elderlyDisabledDependents": 0,
                    "elderlyDependentsInNeedOfCare": 0,
                    "otherDependents": 0,
                    "otherDisabledDependents": 0,
                },
                "youngEmployee": False,
            }
        ],
        "settlementsBehaviour": {
            "netAmountToRecoverEnabled": False,
            "netDirectCompensationEnabled": False
        },
        "companyId": ""
    }

    def __init__(
        self,
        client,
        person_ess_reference: str,
        company_id: str,
        person_id: Optional[str] = None,
        postal_code: Optional[str] = None,
        with_partner: bool = False,
        date_of_birth: Optional[str] = None,
        ssin: Optional[str] = None,
        age_category: Optional[Literal["youth", "senior"]] = None,
        skip_if_exists: bool = False,
        validate_responses: bool = True
    ):
        self.client = client
        self.service = EmployerEmployeeService
        self.company_id = company_id
        self.with_partner = with_partner
        self.faker = fake
        self.person_id: Optional[str] = None
        self.overrides: Dict = {}
        self.age_category = age_category
        self.skip_if_exists = skip_if_exists
        self.was_skipped: bool = False
        self.involuntary_part_times: Optional[List[Dict]] = None
        self.progressive_work_resumption_permissions: Optional[List[Dict]] = None
        self.validate_responses = validate_responses
        self.person_id = person_id
        self.person_ess_reference = person_ess_reference
        self.postal_code = postal_code

        if date_of_birth:
            self.date_of_birth = date_of_birth
        else:
            if age_category == "youth":
                min_age, max_age = 19, 24
            elif age_category == "senior":
                min_age, max_age = 58, 64
            else:
                min_age, max_age = 25, 57

            self.date_of_birth = self.faker.date_of_birth(
                minimum_age=min_age, maximum_age=max_age
            ).isoformat()

        birth_year, birth_month, birth_day = self.date_of_birth.split("-")
        self.ssin = ssin or self.faker.ssin(
            year=int(birth_year), month=int(birth_month), day=int(birth_day)
        )
        self.body = copy.deepcopy(
            self.PERSON_PARTNER_TEMPLATE if with_partner else self.PERSON_ALONE_TEMPLATE
        )
        self._apply_defaults()

    def set_person_ess_reference(self, ess_reference: str):
        """Set the ESS reference for the person."""
        self.person_ess_reference = ess_reference
        self.body["essReference"] = self.person_ess_reference

    def _apply_defaults(self):
        """Apply default faker values to the template."""
        self.body["address"]["city"] = self.faker.city()
        self.body["address"]["houseNumber"] = str(
            self.faker.random_int(min=1, max=200 if self.with_partner else 1000)
        )
        self.body["address"]["postalCode"] = self.faker.postcode() if not self.postal_code else self.postal_code
        self.body["address"]["street"] = self.faker.street_name()

        self.body["personName"]["firstName"] = self.faker.first_name()
        self.body["personName"]["lastName"] = self.faker.last_name()

        self.body["birthDate"] = self.date_of_birth
        self.body["essReference"] = self.person_ess_reference
        self.body["ssin"] = self.ssin

        self.body["languages"]["officialLanguage"] = self.faker.random_element(
            elements=("DUTCH", "FRENCH", "GERMAN")
        )
        self.body["languages"]["usedLanguage"] = self.faker.random_element(
            elements=("DUTCH", "FRENCH", "GERMAN", "ENGLISH")
        )

        if self.with_partner:
            self.body["fiscalSituations"][0]["currentCivilState"] = (
                self.faker.random_element(
                    elements=("MARRIED", "LEGALLY_COHABITING", "DE_FACTO_SEPARATED")
                )
            )
        else:
            self.body["fiscalSituations"][0]["currentCivilState"] = (
                self.faker.random_element(
                    elements=("SINGLE", "WIDOW_OR_WIDOWER", "SEPARATED_FROM_BED_AND_BOARD", "DIVORCED")
                )
            )

        self.body["fiscalSituations"][0]["dependents"]["dependentChildren"] = (
            self.faker.random_int(min=0, max=2)
        )
        self.body["fiscalSituations"][0]["dependents"]["disabledDependentChildren"] = (
            self.faker.random_int(min=0, max=1)
        )
        self.body["companyId"] = self.company_id

    def with_global_attributes(
        self,
        person_ess_reference: Optional[str] = None,
        date_of_birth: Optional[str] = None,
        ssin: Optional[str] = None,
    ) -> "PersonV2":
        """Override global attributes."""
        if person_ess_reference:
            self.person_ess_reference = person_ess_reference
            self.body["essReference"] = person_ess_reference
        if date_of_birth:
            self.date_of_birth = date_of_birth
            self.body["birthDate"] = date_of_birth
        if ssin:
            self.ssin = ssin
            self.body["ssin"] = ssin
        return self

    def with_overrides(self, overrides: Dict) -> "PersonV2":
        """Set field overrides for the person body."""
        self.overrides = overrides
        return self

    def _merge_overrides(self, body: Dict) -> Dict:
        """Deep merge overrides into the body."""
        if not self.overrides:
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

        return deep_merge(body, self.overrides)

    async def get_person_by_ess_reference(self, ess_reference: str) -> Dict:
        """Retrieve person details using ESS reference."""
        response = await self.service.test_support.persons.by_ess_reference.get(self.client, ess_reference)
        if response.body is not None and response.body != {}:
            return {
                "person_id": response.body.get("personId"),
                "ssin": response.body.get("ssin"),
                "person_ess_reference": response.body.get("essReference"),
                "company_id": None,
                "skipped": False,
            }

        return {}

    async def _check_person_exists(self) -> bool:
        """Check if person already exists."""
        try:
            response = await self.service.test_support.persons.by_ess_reference.get(
                self.client, self.person_ess_reference
            )
            return response.body is not None and response.body != {}
        except httpx.RequestError:
            return False

    async def add_involuntary_part_times(
        self,
        involuntary_part_times: Optional[List[Dict]] = None,
    ) -> Dict:
        """Add involuntary part times to the created person."""
        if not involuntary_part_times and not self.involuntary_part_times:
            return {"status": None, "body": None}

        if not involuntary_part_times:
            involuntary_part_times = self.involuntary_part_times

        body = {
            "period": calculate_global_period(involuntary_part_times) if involuntary_part_times else {"startDate": "", "endDate": ""},
            "involuntaryPartTimes": copy.deepcopy(involuntary_part_times),
        }
        logger.info(f"Adding involuntary part times with body: {body} for person ID: {self.person_id}")
        response = await self.service.v2.persons.by_id.involuntary_part_times.put(
            self.client, self.person_id, body
        )

        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to add involuntary part times. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    async def add_progressive_work_resumption_permissions(
        self,
        progressive_work_resumption_permissions: Optional[List[Dict]] = None,
    ) -> Dict:
        """Add progressive work resumption permissions to the created person."""
        if not progressive_work_resumption_permissions and not self.progressive_work_resumption_permissions:
            return {"status": None, "body": None}

        if not progressive_work_resumption_permissions:
            progressive_work_resumption_permissions = self.progressive_work_resumption_permissions

        body = {
            "impactedPeriod": calculate_global_period(progressive_work_resumption_permissions) if progressive_work_resumption_permissions else {"startDate": "", "endDate": ""},
            "progressiveWorkResumptionPermissions": copy.deepcopy(progressive_work_resumption_permissions),
        }
        logger.info(f"Adding progressive work resumption permissions with body: {body} for person ID: {self.person_id}")
        response = await self.service.v2.persons.by_id.progressive_work_resumption_permissions.put(
            self.client, self.person_id, body
        )

        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to add progressive work resumption permissions. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    async def build(self) -> Dict:
        """Create the person using EmployerEmployeeService V2."""
        if self.skip_if_exists and await self._check_person_exists():
            self.was_skipped = True
            response = await self.service.test_support.persons.by_ess_reference.get(
                self.client, self.person_ess_reference
            )
            self.person_id = response.body.get("personId") if response.body else None
            self.ssin = response.body.get("ssin") if response.body else None
            logger.info(f"Person with ESS reference {self.person_ess_reference} already exists. Skipping creation.")
            return {
                "person_id": self.person_id,
                "ssin": self.ssin,
                "person_ess_reference": self.person_ess_reference,
                "company_id": self.company_id,
                "skipped": True,
            }

        merged_body = self._merge_overrides(self.body)
        logger.info(f"Creating person with body: {merged_body}")
        response = await self.service.v2.persons.post(self.client, merged_body)
        logger.info(f"Create person response: Status {response.status}, Body: {response.body}")
        if self.validate_responses and response.status != 201:
            raise ExecutionException(f"Failed to create person. Status: {response.status}, Body: {response.body}")
        if response.status == 201:
            person_data = await self.service.test_support.persons.by_ess_reference.get(
                self.client, self.person_ess_reference
            )
            self.person_id = person_data.body.get("personId") if person_data.body else None

        await self.add_involuntary_part_times()
        await self.add_progressive_work_resumption_permissions()

        return {
            "person_id": self.person_id,
            "ssin": self.ssin,
            "person_ess_reference": self.person_ess_reference,
            "company_id": self.company_id,
            "skipped": False,
        }

    def get_body(self) -> Dict:
        """Get the current body without creating the person."""
        return self._merge_overrides(self.body)
