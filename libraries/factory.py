import logging
from typing import Optional, Dict, Literal, List

from libraries.companyV2 import CompanyV2
from libraries.personV2 import PersonV2
from libraries.agreementV2 import AgreementV2
from libraries.company_carV2 import CompanyCarV2
from libraries.performances import PerformancesBuilder
from libraries.working_times import WorkingTimesBuilder
from libraries.onboarding import OnboardingBuilder

from resources.utils.date_helpers import get_date
from resources.actions.wages import WageProcessWorkflow
from resources.actions.events import EventsWorkflow

logger = logging.getLogger(__name__)

class BuilderFactory:
    """Factory for creating related builders with shared configuration."""

    def __init__(
        self,
        client,
        # Shared date configuration
        global_start_date: Optional[str] = None,
        global_end_date: Optional[str] = None,
        generate_end_date: bool = True,
        # Shared finalization configuration
        finalization_group: Optional[str] = None,
        # Idempotency configuration
        skip_if_exists: bool = False,
        # Validation configuration
        validate_responses: bool = True,
    ):
        """Initialize BuilderFactory.

        Parameters:
            client: The API client
            global_start_date: Optional global start date for all builders (YYYY-MM-DD)
            global_end_date: Optional global end date for all builders (YYYY-MM-DD)
            generate_end_date: Whether to generate end dates if not provided
            finalization_group: Optional shared finalization group
            skip_if_exists: If True, checks if resources exist before creating them
            validate_responses: If True, validates API responses and raises exceptions on errors
                Default: True. Set to False for negative testing scenarios
        """
        self.client = client
        self.service_group_id = None
        # Shared configuration
        self.global_start_date = global_start_date
        self.global_end_date = global_end_date
        self.generate_end_date = generate_end_date
        self.finalization_group = finalization_group
        self.skip_if_exists = skip_if_exists
        self.validate_responses = validate_responses
        self.agreement_id = None

        # Track created resources for easy reference
        self._created_resources: Dict = {
            "companies": [],
            "persons": [],
            "agreements": [],
            "company_cars": [],
            "performances": [],
            "working_times": [],
        }

    def create_company(self, company_ess_reference: str, **kwargs) -> CompanyV2:
        """Create a CompanyBuilder with global configuration."""
        return CompanyV2(
            self.client,
            company_ess_reference=company_ess_reference,
            start_date=kwargs.pop("start_date", self.global_start_date),
            end_date=kwargs.pop("end_date", self.global_end_date),
            generate_end_date=kwargs.pop("generate_end_date", self.generate_end_date),
            skip_if_exists=kwargs.pop("skip_if_exists", self.skip_if_exists),
            validate_responses=kwargs.pop("validate_responses", self.validate_responses),
            transferred_employer_target_group_deductions=kwargs.pop("transferred_employer_target_group_deductions", None),
            **kwargs,
        )

    def create_person(
        self, company_id:str, person_ess_reference: str, **kwargs
    ) -> PersonV2:
        """Create a PersonBuilder with global configuration."""
        return PersonV2(
            self.client,
            company_id=company_id,
            person_ess_reference=person_ess_reference,
            skip_if_exists=kwargs.pop("skip_if_exists", self.skip_if_exists),
            validate_responses=kwargs.pop("validate_responses", self.validate_responses),
            **kwargs,
        )

    def create_agreement(
        self,
        person_id: str,
        company_id: str,
        service_group_id:str,
        agreement_type: Literal["employee", "IBO", "managing_director"] = "employee",
        is_flexi: bool = False,
        is_student: bool = False,
        full_time_basic_wage: Optional[float] = None,
        ess_agreement: Optional[str] = None,
        agreement_sequence: Optional[int] = None,
        agreement_ess_reference: Optional[str] = None,
        termination_reason: Optional[str] = None,
        **kwargs,
    ) -> AgreementV2:
        """Create an AgreementBuilder with global configuration."""
        # Validate that flexi agreements have an end_date
        end_date = kwargs.get("end_date", self.global_end_date)
        if is_flexi and not end_date:
            raise ValueError("Flexi agreements require an end_date to be specified")

        return AgreementV2(
            self.client,
            person_id=person_id,
            company_id=company_id,
            service_group_id=service_group_id,
            agreement_type=agreement_type,
            is_flexi=is_flexi,
            is_student=is_student,
            full_time_basic_wage=full_time_basic_wage,
            ess_agreement=ess_agreement,
            agreement_sequence=agreement_sequence,
            agreement_ess_reference=agreement_ess_reference,
            termination_reason=termination_reason,
            start_date=kwargs.pop("start_date", self.global_start_date),
            end_date=kwargs.pop("end_date", self.global_end_date),
            generate_end_date=kwargs.pop("generate_end_date", self.generate_end_date),
            finalization_group=kwargs.pop("finalization_group", self.finalization_group),
            imposed_wage_elements=kwargs.pop("imposed_wage_elements", None),
            overwrite_imposed=kwargs.pop("overwrite_imposed", False),
            skip_if_exists=kwargs.pop("skip_if_exists", self.skip_if_exists),
            validate_responses=kwargs.pop("validate_responses", self.validate_responses),
            sales_representative=kwargs.pop("sales_representative", False),
            **kwargs,
        )

    def create_company_car(
        self,
        company_id:str,
        company_car_ess_reference: Optional[str] = None,
        **kwargs,
    ) -> CompanyCarV2:
        """Create a CompanyCarBuilder with global configuration."""
        return CompanyCarV2(
            self.client,
            company_id=company_id,
            company_car_ess_reference=company_car_ess_reference,
            start_date=kwargs.pop("start_date", self.global_start_date),
            end_date=kwargs.pop("end_date", self.global_end_date),
            generate_end_date=kwargs.pop("generate_end_date", self.generate_end_date),
            skip_if_exists=kwargs.pop("skip_if_exists", self.skip_if_exists),
            validate_responses=kwargs.pop("validate_responses", self.validate_responses),
            **kwargs,
        )

    def create_performances(
        self,
        agreement_id: Optional[str] = None,
        agreement_type: Literal["employee", "managing_director"] = "employee",
        validate_responses: Optional[bool] = None,
    ) -> PerformancesBuilder:
        """Create a PerformancesBuilder with global configuration."""
        self.agreement_id = agreement_id
        if not agreement_id and self._created_resources["agreements"]:
            self.agreement_id = self._created_resources["agreements"][-1]["agreement_id"]

        if not self.agreement_id:
            raise ValueError(
                "agreement_id must be provided either directly "
                "or by creating an agreement first"
            )

        return PerformancesBuilder(
            self.client,
            agreement_id=self.agreement_id,
            agreement_type=agreement_type,
            validate_responses=validate_responses if validate_responses is not None else self.validate_responses,
        )

    def create_working_times(
        self,
        agreement_id: Optional[str] = None,
        validate_responses: Optional[bool] = None,
    ) -> WorkingTimesBuilder:
        """Create a WorkingTimesBuilder with global configuration."""
        agreement_ref = agreement_id
        if not agreement_ref and self._created_resources["agreements"]:
            agreement_ref = self._created_resources["agreements"][-1]["agreement_id"]

        if not agreement_ref:
            raise ValueError(
                "agreement_id must be provided either directly "
                "or by creating an agreement first"
            )

        return WorkingTimesBuilder(
            client=self.client,
            agreement_id=agreement_ref,
            validate_responses=validate_responses if validate_responses is not None else self.validate_responses,
        )

    async def build_and_track_company(
        self,
        company_ess_reference: str,
        **kwargs
    ) -> Dict:
        """Create and build a company, tracking the result."""
        company = self.create_company(company_ess_reference, **kwargs)
        result = await company.build()
        self._created_resources["companies"].append(result)
        return result

    async def build_and_track_person(
        self,
        company_id: str,
        person_ess_reference: str,
        **kwargs
    ) -> Dict:
        """Create and build a person, tracking the result."""
        person = self.create_person(company_id=company_id, person_ess_reference=person_ess_reference, **kwargs)
        result = await person.build()
        self._created_resources["persons"].append(result)
        return result

    async def build_and_track_agreement(
        self,
        person_id: str,
        company_id: str,
        service_group_id:str,
        agreement_type: Literal["employee", "managing_director"] = "employee",
        is_flexi: bool = False,
        is_student: bool = False,
        **kwargs,
    ) -> Dict:
        """Create and build an agreement, tracking the result."""
        if not company_id:
            raise ValueError("company_id must be provided")

        # Validate that flexi agreements have an end_date
        end_date = kwargs.get("end_date", self.global_end_date)
        if is_flexi and not end_date:
            raise ValueError("Flexi agreements require an end_date to be specified")

        agreement = self.create_agreement(
            person_id=person_id,
            company_id=company_id,
            service_group_id=service_group_id,
            agreement_type=agreement_type,
            is_flexi=is_flexi,
            is_student=is_student,
            **kwargs,
        )

        result = await agreement.build()
        self._created_resources["agreements"].append(result)
        return result

    async def build_and_track_company_car(
        self,
        company_id: str,
        company_car_ess_reference: Optional[str] = None,
        agreement_id: Optional[str] = None,
        agreement_type: Literal["employee", "managing_director"] = "employee",
        **kwargs,
    ) -> Dict:
        """Create and build a company car, tracking the result."""
        car = self.create_company_car(
            company_id=company_id,
            company_car_ess_reference=company_car_ess_reference,
            **kwargs,
        )
        result = await car.build(
            agreement_id=agreement_id,
            agreement_type=agreement_type,
        )
        self._created_resources["company_cars"].append(result)
        return result

    async def build_and_track_performances(
        self,
        agreement_ess_reference: Optional[str] = None,
        agreement_type: Literal["employee", "managing_director"] = "employee",
        performances: Optional[List[Dict]] = None,
        skip_weekends: bool = False,
    ) -> Dict:
        """Create and build performances, tracking the result."""
        perf = self.create_performances(
            agreement_id=agreement_ess_reference,
            agreement_type=agreement_type,
        )

        if performances:
            perf.add_performances(performances, skip_weekends=skip_weekends)

        result = await perf.build()
        self._created_resources["performances"].append(result)
        return result

    async def build_and_track_working_times(
        self,
        agreement_ess_reference: Optional[str] = None,
        working_times: Optional[List[Dict]] = None,
        hours_per_day: Optional[Dict] = None,
        denominator: Optional[float] = None,
    ) -> Dict:
        """Create and build working times, tracking the result."""
        wt = self.create_working_times(agreement_id=agreement_ess_reference)

        if working_times:
            wt.add_working_times(working_times)
        elif hours_per_day and self.global_start_date and self.global_end_date:
            wt.add_simple_weekly_schedule(
                start_date=self.global_start_date,
                end_date=self.global_end_date,
                hours_per_day=hours_per_day,
                denominator=denominator,
            )

        result = await wt.build()
        self._created_resources["working_times"].append(result)
        return result

    def clear_tracking(self) -> None:
        """Clear all tracked resources."""
        self._created_resources = {
            "companies": [],
            "persons": [],
            "agreements": [],
            "company_cars": [],
            "performances": [],
            "working_times": [],
        }

    def _get_wage_workflow_params(
        self,
        agreement_ess_reference: Optional[str] = None,
        company_ess_reference: Optional[str] = None,
    ) -> Dict:
        """Extract parameters needed for WageProcessWorkflow from tracked resources."""
        # Get agreement reference
        if not agreement_ess_reference and self._created_resources["agreements"]:
            agreement_data = self._created_resources["agreements"][-1]
            agreement_ess_reference = agreement_data["agreement_ess_reference"]

        # Get company reference
        if not company_ess_reference:
            if self._created_resources["companies"]:
                company_ess_reference = self._created_resources["companies"][-1]["company_ess_reference"]
            elif agreement_ess_reference and self._created_resources["agreements"]:
                agreement_data = next(
                    (agr for agr in self._created_resources["agreements"]
                        if agr["agreement_ess_reference"] == agreement_ess_reference),
                    None,
                )
                if agreement_data and "service_group" in agreement_data:
                    company_ess_reference = agreement_data["service_group"].replace("SG-", "")

        if not company_ess_reference:
            tracked_companies = len(self._created_resources["companies"])
            tracked_agreements = len(self._created_resources["agreements"])
            raise ValueError(
                f"Cannot determine company_ess_reference. "
                f"Tracked resources: {tracked_companies} companies, {tracked_agreements} agreements. "
                f"Either provide company_ess_reference explicitly or create a company/agreement first."
            )

        # Get ess_agreement and finalization_group
        ess_agreement = None
        finalization_group = self.finalization_group

        if agreement_ess_reference and self._created_resources["agreements"]:
            agreement_data = next(
                (agr for agr in self._created_resources["agreements"]
                    if agr["agreement_ess_reference"] == agreement_ess_reference),
                None,
            )
            if agreement_data:
                ess_agreement = agreement_data.get("ess_agreement")
                if finalization_group is None:
                    finalization_group = agreement_data.get("finalization_group")

        return {
            "company_ess_reference": company_ess_reference,
            "ess_agreement": ess_agreement,
            "finalization_group_code": finalization_group,
        }

    def get_wage_workflow(
        self,
        agreement_ess_reference: Optional[str] = None,
        company_ess_reference: Optional[str] = None,
    ) -> WageProcessWorkflow:
        """Get a configured WageProcessWorkflow instance.
        
        Creates a workflow with parameters extracted from tracked resources.
        This allows direct access to all wage workflow methods while still
        benefiting from automatic parameter extraction.
        
        Parameters:
            agreement_ess_reference: Agreement ESS reference (uses last created if not provided)
            company_ess_reference: Company ESS reference (uses last created if not provided)
            
        Returns:
            Configured WageProcessWorkflow instance
            
        Example:
            ```python
            # Create setup
            setup = await factory.create_full_setup(...)
            
            # Get workflow and use directly
            workflow = factory.get_wage_workflow()
            results = await workflow.get_wage_results("2024-01-31")
            await workflow.finalize_employee_wages("2024-01-31")
            ```
        """
        params = self._get_wage_workflow_params(agreement_ess_reference, company_ess_reference)

        return WageProcessWorkflow(
            client=self.client,
            **params,
        )

    def get_events_workflow(self) -> EventsWorkflow:
        """Get a configured EventsWorkflow instance.
        
        Returns:
            Configured EventsWorkflow instance
            
        Example:
            ```python
            events = factory.get_events_workflow()
            wage_events = await events.get_wage_calculation_public_events(calc_id)
            ```
        """
        return EventsWorkflow(client=self.client)

    async def validate_wage_results(
        self,
        agreement_ess_reference: Optional[str] = None,
        company_ess_reference: Optional[str] = None,
        wage_validation_end_date: Optional[str] = None,
        timeout_seconds: int = 60,
        poll_interval_seconds: int = 2,
    ) -> Dict:
        """Validate wage results for an agreement.
        
        Convenience wrapper that gets a wage workflow and validates results.
        
        Parameters:
            agreement_ess_reference: Agreement ESS reference (uses last created if not provided)
            company_ess_reference: Company ESS reference (uses last created if not provided)
            wage_validation_end_date: End date for validation (default: 2 months from now)
            timeout_seconds: Maximum time to wait for results (default: 60)
            poll_interval_seconds: Polling interval in seconds (default: 2)
            
        Returns:
            Dict containing validation results
        """
        if wage_validation_end_date is None or wage_validation_end_date == "":
            wage_validation_end_date = get_date(months=2, day=31)

        wage_workflow = self.get_wage_workflow(agreement_ess_reference, company_ess_reference)

        return await wage_workflow.validate_wage_results(
            wage_period_end_date=wage_validation_end_date,
            timeout_seconds=timeout_seconds,
            poll_interval_seconds=poll_interval_seconds,
        )

    async def create_full_setup_with_onboarding(
        self,
        company_ess_reference: str,
        person_ess_reference: str,
        with_partner: bool = False,
        age_category: Optional[Literal["youth", "senior"]] = None,
        postal_code: Optional[str] = None,
        agreement_type: Literal["employee", "IBO", "managing_director"] = "employee",
        is_flexi: bool = False,
        full_time_basic_wage: Optional[float] = None,
        wage_category_name: Optional[str] = None,
        nature_of_work: Optional[str] = None,
        is_student: bool = False,
        with_company_car: bool = False,
        company_car_ess_reference: Optional[str] = None,
        fuel_type: Optional[str] = None,
        skip_if_exists: Optional[bool] = None,
        validate_wages: bool = True,
        wage_validation_end_date: Optional[str] = None,
        company_start_date: Optional[str] = None,
        company_end_date: Optional[str] = None,
        agreement_start_date: Optional[str] = None,
        agreement_end_date: Optional[str] = None,
        transferred_employer_target_group_deductions: Optional[Dict] = None,
        joint_committee: Optional[str] = None,
        nsso_worker_code: Optional[str] = None,
        nsso_employer_class_code: Optional[str] = None
    ) -> Dict:
        """
        Create a complete setup with company, person, agreement, and optionally a company car using the OnboardingBuilder.

        """
        _skip_if_exists = skip_if_exists if skip_if_exists is not None else self.skip_if_exists
        # Validate that flexi agreements have an end_date
        _agreement_end_date = agreement_end_date if agreement_end_date is not None else self.global_end_date
        if is_flexi and not _agreement_end_date:
            raise ValueError("Flexi agreements require an end_date."+
                "Set global_end_date in BuilderFactory or provide agreement_end_date parameter")
        if agreement_type == "IBO" and not _agreement_end_date:
            raise ValueError("IBO agreements require an end_date."+
                "Set global_end_date in BuilderFactory or provide agreement_end_date parameter")
        company_start_date = company_start_date if company_start_date is not None else self.global_start_date
        company_end_date = company_end_date if company_end_date is not None else self.global_end_date
        transferred_employer_target_group_deductions = transferred_employer_target_group_deductions if transferred_employer_target_group_deductions else None

        onboarding = OnboardingBuilder(
            client=self.client,
            company_ess_reference=company_ess_reference,
            person_ess_reference=person_ess_reference,
            start_date=company_start_date,
            end_date=company_end_date,
            validate_responses=self.validate_responses,
            transferred_employer_target_group_deductions=transferred_employer_target_group_deductions,
            order_automatically=True,
            with_partner=with_partner,
            age_category=age_category,
            postal_code=postal_code
        )
        onboarding_result = await onboarding.build()
        logger.info(f"Onboarding result: {onboarding_result}")
        company_result = onboarding_result["company"]
        self._created_resources["companies"].append(company_result)
        person_result = onboarding_result["person"]
        self._created_resources["persons"].append(person_result)
        self.service_group_id= company_result["contract_data"]["serviceGroups"][0]["serviceGroupId"]
        logger.info(f"will use service_group_id: {self.service_group_id} for agreement creation")
        logger.info(f"Created company {company_result}")
        logger.info(f"Created person {person_result}")

        agreement_kwargs = {"skip_if_exists": _skip_if_exists}
        if agreement_start_date is not None:
            agreement_kwargs["start_date"] = agreement_start_date
        if agreement_end_date is not None:
            agreement_kwargs["end_date"] = agreement_end_date
        if joint_committee is not None:
            agreement_kwargs["joint_committee"] = joint_committee
        if nsso_worker_code is not None:
            agreement_kwargs["nsso_worker_code"] = nsso_worker_code
        if nsso_employer_class_code is not None:
            agreement_kwargs["nsso_employer_class_code"] = nsso_employer_class_code
        logger.info(f"Creating agreement with kwargs: {agreement_kwargs}")

        agreement = self.create_agreement(
            person_id=person_result["person_id"],
            company_id=company_result["company_id"],
            service_group_id=self.service_group_id,
            ess_agreement=f"{person_ess_reference}",
            agreement_type=agreement_type,
            is_flexi=is_flexi,
            full_time_basic_wage=full_time_basic_wage,
            wage_category_name=wage_category_name,
            nature_of_work=nature_of_work,
            is_student=is_student,
            **agreement_kwargs
        )
        agreement_result = await agreement.build()
        self._created_resources["agreements"].append(agreement_result)

        result = {
            "company": company_result,
            "person": person_result,
            "agreement": agreement_result,
        }

        if with_company_car:
            car_kwargs = {"skip_if_exists": _skip_if_exists}
            if fuel_type:
                car_kwargs["fuel_type"] = fuel_type

            car = self.create_company_car(
                company_id=company_result["company_id"],
                company_car_ess_reference=company_car_ess_reference,
                **car_kwargs,
            )
            car_result = await car.build(
                agreement_id=agreement_result["agreement_id"],
                agreement_type=agreement_type,
                is_flexi=is_flexi,
            )
            self._created_resources["company_cars"].append(car_result)
            result["company_car"] = car_result
        if agreement_type == "IBO":
            # For IBO agreements, we don't validate wages, because there is no basic wage info
            validate_wages = False
        if validate_wages:
            logging.info(f'Validating wage results for created setup... using wage_validation_end_date: {wage_validation_end_date}')
            validation_result = await self.validate_wage_results(
                agreement_ess_reference=agreement_result["agreement_ess_reference"],
                company_ess_reference=company_ess_reference,
                wage_validation_end_date=wage_validation_end_date,
            )
            result["wage_validation"] = validation_result

        return result

    async def create_full_setup(
        self,
        company_ess_reference: str,
        person_ess_reference: str,
        with_partner: bool = False,
        age_category: Optional[Literal["youth", "senior"]] = None,
        postal_code: Optional[str] = None,
        agreement_type: Literal["employee", "IBO", "managing_director"] = "employee",
        is_flexi: bool = False,
        full_time_basic_wage: Optional[float] = None,
        wage_category_name: Optional[str] = None,
        nature_of_work: Optional[str] = None,
        is_student: bool = False,
        sales_representative: bool = False,
        with_company_car: bool = False,
        company_car_ess_reference: Optional[str] = None,
        fuel_type: Optional[str] = None,
        skip_if_exists: Optional[bool] = None,
        validate_wages: bool = True,
        wage_validation_end_date: Optional[str] = None,
        company_start_date: Optional[str] = None,
        company_end_date: Optional[str] = None,
        agreement_start_date: Optional[str] = None,
        agreement_end_date: Optional[str] = None,
        transferred_employer_target_group_deductions: Optional[Dict] = None,
        joint_committee: Optional[str] = None,
        nsso_worker_code: Optional[str] = None,
        nsso_employer_class_code: Optional[str] = None,
        wage_type: Optional[str] = None,
        retired: bool = False,
    ) -> Dict:
        """Create a complete setup with company, person, agreement, and optionally a company car.
        
        Parameters:
            company_ess_reference: str - The ESS reference of the company
            person_ess_reference: str - The ESS reference of the person
            with_partner: bool - Whether to include a partner in the setup (default: False)
            age_category: Optional[Literal["youth", "senior"]] - Age category for the person (default: None)
            postal_code: Optional[str] - Postal code for the person's address (default: None)
            agreement_type: Literal["employee", "managing_director"] - Type of agreement to create (default: "employee")
            full_time_basic_wage: Optional[float] - Full time basic wage amount (default: None)
            wage_category_name: Optional[str] - Wage category/scale name (default: None)
            nature_of_work: Optional[str] - Nature of work for the agreement (default: None)
            is_student: bool - Whether the person is a student (default: False)
            sales_representative: bool - Whether the person is a sales representative (default: False)
            with_company_car: bool - Whether to include a company car in the setup (default: False)
            company_car_ess_reference: Optional[str] - The ESS reference of the company car (default: None)
            fuel_type: Optional[str] - Fuel type for the company car (default: None)
            skip_if_exists: Optional[bool] - Whether to skip creation if resources already exist (default: None)
            validate_wages: bool - If True, validate wage results after creation (default: True)
            wage_validation_end_date: Optional[str] - End date for wage validation (default: 2 months from now)
            company_start_date: Optional[str] - Override start date for company (default: uses global_start_date)
            company_end_date: Optional[str] - Override end date for company (default: uses global_end_date)
            agreement_start_date: Optional[str] - Override start date for agreement (default: uses global_start_date)
            agreement_end_date: Optional[str] - Override end date for agreement (default: uses global_end_date)
            transferred_employer_target_group_deductions: Optional[Dict] - 
                Target group deductions configuration to include during company creation
            joint_committee: Optional[str] - Joint committee code to use for agreement creation (default: None)
            nsso_worker_code: Optional[str] - NSSO worker code to use for agreement creation (default: None)
            nsso_employer_class_code: Optional[str] - NSSO employer class code to use for agreement creation (default: None)
            wage_type: Optional[str] - Wage type to use for agreement creation (default: None)
            retired: indicates if a the agreement is for a retired person
        """
        _skip_if_exists = skip_if_exists if skip_if_exists is not None else self.skip_if_exists

        # Validate that flexi agreements have an end_date
        _agreement_end_date = agreement_end_date if agreement_end_date is not None else self.global_end_date
        if is_flexi and not _agreement_end_date:
            raise ValueError("Flexi agreements require an end_date."+
                "Set global_end_date in BuilderFactory or provide agreement_end_date parameter")
        if agreement_type == "IBO" and not _agreement_end_date:
            raise ValueError("IBO agreements require an end_date."+
                "Set global_end_date in BuilderFactory or provide agreement_end_date parameter")

        company_kwargs = {"skip_if_exists": _skip_if_exists}
        if company_start_date is not None:
            company_kwargs["start_date"] = company_start_date
        if company_end_date is not None:
            company_kwargs["end_date"] = company_end_date
        if transferred_employer_target_group_deductions is not None:
            company_kwargs["transferred_employer_target_group_deductions"] = transferred_employer_target_group_deductions

        company = self.create_company(company_ess_reference, **company_kwargs)
        company_result = await company.build()
        self._created_resources["companies"].append(company_result)
        self.service_group_id= company_result["contract_data"]["serviceGroups"][0]["serviceGroupId"]

        person = self.create_person(
            company_id=company_result["company_id"],
            person_ess_reference=person_ess_reference,
            with_partner=with_partner,
            age_category=age_category,
            postal_code=postal_code,
            skip_if_exists=_skip_if_exists,
        )
        person_result = await person.build()
        self._created_resources["persons"].append(person_result)

        agreement_kwargs = {"skip_if_exists": _skip_if_exists}
        if agreement_start_date is not None:
            agreement_kwargs["start_date"] = agreement_start_date
        if agreement_end_date is not None:
            agreement_kwargs["end_date"] = agreement_end_date
        if joint_committee is not None:
            agreement_kwargs["joint_committee"] = joint_committee
        if nsso_worker_code is not None:
            agreement_kwargs["nsso_worker_code"] = nsso_worker_code
        if nsso_employer_class_code is not None:
            agreement_kwargs["nsso_employer_class_code"] = nsso_employer_class_code
        if wage_type is not None:
            agreement_kwargs["wage_type"] = wage_type
        agreement_kwargs["retired"] = retired
        agreement = self.create_agreement(
            person_id=person_result["person_id"],
            company_id=company_result["company_id"],
            service_group_id=self.service_group_id,
            ess_agreement=f"{person_ess_reference}",
            agreement_type=agreement_type,
            is_flexi=is_flexi,
            sales_representative=sales_representative,
            full_time_basic_wage=full_time_basic_wage,
            wage_category_name=wage_category_name,
            nature_of_work=nature_of_work,
            is_student=is_student,
            **agreement_kwargs
        )
        agreement_result = await agreement.build()
        self._created_resources["agreements"].append(agreement_result)

        result = {
            "company": company_result,
            "person": person_result,
            "agreement": agreement_result,
        }

        if with_company_car:
            car_kwargs = {"skip_if_exists": _skip_if_exists}
            if fuel_type:
                car_kwargs["fuel_type"] = fuel_type

            car = self.create_company_car(
                company_id=company_result["company_id"],
                company_car_ess_reference=company_car_ess_reference,
                **car_kwargs,
            )
            car_result = await car.build(
                agreement_id=agreement_result["agreement_id"],
                agreement_type=agreement_type,
                is_flexi=is_flexi,
            )
            self._created_resources["company_cars"].append(car_result)
            result["company_car"] = car_result
        if validate_wages:
            logging.info(f'Validating wage results for created setup... using wage_validation_end_date: {wage_validation_end_date}')
            validation_result = await self.validate_wage_results(
                agreement_ess_reference=agreement_result["agreement_ess_reference"],
                company_ess_reference=company_ess_reference,
                wage_validation_end_date=wage_validation_end_date,
            )
            result["wage_validation"] = validation_result

        return result

    def get_last_created(self, resource_type: str) -> Optional[Dict]:
        """Get the last created resource of a specific type."""
        resources = self._created_resources.get(resource_type, [])
        return resources[-1] if resources else None

    def get_all_created(self, resource_type: str) -> list:
        """Get all created resources of a specific type."""
        return self._created_resources.get(resource_type, [])

    def _get_tracked_agreement(self, agreement_ess_reference: str) -> Dict:
        """Get tracked agreement data by ESS reference."""
        agreement_data = next(
            (agr for agr in self._created_resources["agreements"]
                if agr["agreement_ess_reference"] == agreement_ess_reference),
            None,
        )

        if not agreement_data:
            raise ValueError(
                f"Agreement {agreement_ess_reference} not found in tracked resources. "
                "Use build_and_track_agreement() to track agreements."
            )

        return agreement_data

    def _get_tracked_person(self, person_ess_reference: str) -> Dict:
        """Get tracked person data by ESS reference."""
        person_data = next(
            (person for person in self._created_resources["persons"]
                if person["person_ess_reference"] == person_ess_reference),
            None,
        )

        if not person_data:
            raise ValueError(
                f"Person {person_ess_reference} not found in tracked resources. "
                "Use build_and_track_person() to track persons."
            )

        return person_data

    async def update_agreement_basic_wages(
        self,
        agreement_ess_reference: str,
        full_time_basic_wage: Optional[float] = None,
        wage_type: Optional[str] = None,
        wage_category_name: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> Dict:
        """Update basic wages for an existing agreement."""
        agreement_data = self._get_tracked_agreement(agreement_ess_reference)
        logger.info(f"Found agreement data: {agreement_data}")

        builder = AgreementV2(
            client=self.client,
            agreement_id=agreement_data["agreement_id"],
            company_id=agreement_data["company_id"],
            person_id=agreement_data["person_id"],
            service_group_id=agreement_data["service_group_id"],
            agreement_type=agreement_data["agreement_type"],
            is_flexi=agreement_data["is_flexi"],
            agreement_ess_reference=agreement_ess_reference,
            validate_responses=self.validate_responses,
        )

        response = await builder.add_basic_wages(
            full_time_basic_wage=full_time_basic_wage,
            wage_type=wage_type,
            wage_category_name=wage_category_name,
            start_date=start_date,
            end_date=end_date,
        )

        return {
            "agreement_ess_reference": agreement_ess_reference,
            "updated_wage": full_time_basic_wage,
            "updated_wage_type": wage_type,
            "response_status": response["status"],
            "response_body": response["body"],
        }

    async def update_agreement_imposed_gross_wage_elements(
        self,
        agreement_ess_reference: str,
        imposed_wage_elements: List[Dict],
        overwrite: bool = False
    ) -> Dict:
        """Update imposed gross wage elements for an existing agreement."""
        agreement_data = self._get_tracked_agreement(agreement_ess_reference)
        logger.info(f"Found agreement data: {agreement_data}")

        builder = AgreementV2(
            client=self.client,
            agreement_id=agreement_data["agreement_id"],
            start_date=agreement_data["start_date"],
            generate_end_date=False,
            person_id=agreement_data["person_id"],
            company_id=agreement_data["company_id"],
            service_group_id=agreement_data["service_group_id"],
            finalization_group=agreement_data.get('finalization_group', None),
            agreement_type=agreement_data["agreement_type"],
            nature_of_work=agreement_data.get("nature_of_work", None),
            is_flexi=agreement_data.get("is_flexi", False),
            is_student=agreement_data.get("is_student", False),
            agreement_ess_reference=agreement_ess_reference,
            imposed_wage_elements=imposed_wage_elements,
            overwrite_imposed=overwrite,
            validate_responses=self.validate_responses,
        )

        response = await builder.add_imposed_gross_wage_elements()

        return {
            "agreement_ess_reference": agreement_ess_reference,
            "updated_imposed_wage_elements": imposed_wage_elements,
            "response_status": response["status"],
            "response_body": response["body"],
        }

    async def update_agreement_activation_allowance(
        self,
        agreement_ess_reference: str,
        start_date: str,
        type_code: Literal["ACTIVA_BRUSSELS", "ACTIVA_BRUSSELS_PLUS", "ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY"],
    ) -> Dict:
        """Update activation allowance for an existing structural employee agreement.
        
        Parameters:
            agreement_ess_reference: The ESS reference of the agreement
            start_date: Start date for the allowance (YYYY-MM-DD)
            type_code: Type of activation allowance
        """
        agreement_data = self._get_tracked_agreement(agreement_ess_reference)
        logger.info(f'found agreement data for {agreement_ess_reference}: {agreement_data}')
        if agreement_data["agreement_type"] != "employee":
            raise ValueError("Activation allowances can only be added to employee agreements")

        if agreement_data.get("is_flexi"):
            raise ValueError("Activation allowances cannot be added to flexi agreements")

        # Fail save: Ensure is_student key exists
        try:
            agreement_data["is_student"]
        except KeyError:
            agreement_data["is_student"] = False

        builder = AgreementV2(
            client=self.client,
            person_id=agreement_data["person_id"],
            service_group_id=agreement_data["service_group_id"],
            company_id=agreement_data["company_id"],
            agreement_id=agreement_data["agreement_id"],
            agreement_type=agreement_data["agreement_type"],
            is_flexi=agreement_data["is_flexi"],
            is_student=agreement_data["is_student"],
            agreement_ess_reference=agreement_ess_reference,
            validate_responses=self.validate_responses,
        )

        response = await builder.add_activation_allowance(
            start_date=start_date,
            type_code=type_code,
        )

        return {
            "agreement_ess_reference": agreement_ess_reference,
            "activation_allowance": {
                "start_date": start_date,
                "type": type_code,
            },
            "response_status": response["status"],
            "response_body": response["body"],
        }

    async def update_person_involuntary_part_times(
        self,
        person_ess_reference: str,
        involuntary_part_times: List[Dict],
    ) -> Dict:
        """Update involuntary part-time status for a person."""
        person_data = self._get_tracked_person(person_ess_reference)
        logger.info(f"Person info found: {person_data}")

        builder = PersonV2(
            client=self.client,
            person_id= person_data["person_id"],
            person_ess_reference=person_data["person_ess_reference"],
            company_id=person_data["company_id"],
            validate_responses=self.validate_responses,
        )

        response = await builder.add_involuntary_part_times(involuntary_part_times)

        return {
            "person_ess_reference": person_ess_reference,
            "updated_involuntary_part_times": involuntary_part_times,
            "response_status": response["status"],
            "response_body": response["body"],
        }

    async def update_person_progressive_work_resumption_permissions(
        self,
        person_ess_reference: str,
        progressive_work_resumption_permissions: List[Dict],
    ) -> Dict:
        """Update progressive work resumption permissions for a person."""
        person_data = self._get_tracked_person(person_ess_reference)
        logger.info(f"Found person info: {person_data}")

        builder = PersonV2(
            client=self.client,
            person_ess_reference=person_data["person_ess_reference"],
            company_id=person_data["company_id"],
            person_id=person_data["person_id"],
            validate_responses=self.validate_responses,
        )

        response = await builder.add_progressive_work_resumption_permissions(progressive_work_resumption_permissions)

        return {
            "person_ess_reference": person_ess_reference,
            "updated_progressive_work_resumption_permissions": progressive_work_resumption_permissions,
            "response_status": response["status"],
            "response_body": response["body"],
        }

    async def create_second_agreement(
        self,
        agreement_ess_reference: str,
        start_date: str,
        end_date: Optional[str] = None,
        is_flexi: bool = False,
        is_student: bool = False,
        full_time_basic_wage: Optional[float] = None,
        termination_reason: Optional[str] = None,
        nature_of_work: Optional[str] = None,
        sales_representative: bool = False,
        nsso_worker_code: Optional[str] = None,
        nsso_employer_class_code: Optional[str] = None,
        joint_committee: Optional[str] = None,
        retired: bool = False,
        wage_type: Optional[str] = None,
        wage_category_name: Optional[str] = None,
    ) -> Dict:
        """Create a second agreement for the same person with a new ESS reference.
        
        This method modifies the ESS reference of the agreement to create a second
        agreement for the same person. It uses the existing agreement's details
        and creates a new agreement with a modified ESS reference.
        
        Parameters:
            agreement_ess_reference: The ESS reference of the existing agreement
            start_date: The start date for the new agreement
            end_date: Optional end date for the new agreement (default: None)
            is_flexi: Whether the new agreement is a flexi agreement (default: False)
            is_student: Whether the new agreement is for a student (default: False)
            full_time_basic_wage: Optional full time basic wage for the new agreement (default: None)
            termination_reason: Optional termination reason for the new agreement (default: None)
            nature_of_work: Optional nature of work for the new agreement (default: None)
            sales_representative: Whether the new agreement is for a sales representative (default: False)
            nsso_worker_code: Optional NSSO worker code for the new agreement (default: None)
            nsso_employer_class_code: Optional NSSO employer class code for the new agreement (default: None)
            joint_committee: Optional joint committee code for the new agreement (default: None)
            retired: Whether the new agreement is for a retired person (default: False)
            wage_type: Optional wage type for the new agreement (default: None)
            wage_category_name: Optional wage category name for the new agreement (default: None)
        Returns:
            Dict containing the result of the new agreement creation
        """
        agreement_data = self._get_tracked_agreement(agreement_ess_reference)
        logger.info(f'found agreement data for {agreement_ess_reference}: {agreement_data}')
        if agreement_data["end_date"] is None:
            raise ValueError("Cannot create a second agreement for an open agreement.")

        builder = AgreementV2(
            client=self.client,
            ess_agreement=agreement_data["ess_agreement"],
            person_id=agreement_data["person_id"],
            service_group_id=agreement_data["service_group_id"],
            company_id=agreement_data["company_id"],
            agreement_id=agreement_data["agreement_id"],
            agreement_type=agreement_data["agreement_type"],
            nature_of_work=agreement_data.get("nature_of_work", None) if nature_of_work is None else nature_of_work,
            is_flexi=agreement_data.get("is_flexi", False) if is_flexi is None else is_flexi,
            is_student=agreement_data.get("is_student", False) if is_student is None else is_student,
            agreement_ess_reference=agreement_ess_reference,
            validate_responses=self.validate_responses,
            finalization_group=agreement_data.get('finalization_group', None),
            full_time_basic_wage=full_time_basic_wage,
            termination_reason=termination_reason,
            sales_representative=sales_representative,
            nsso_worker_code=nsso_worker_code,
            nsso_employer_class_code=nsso_employer_class_code,
            joint_committee=joint_committee,
            retired=retired,
            wage_type=wage_type,
            wage_category_name=wage_category_name
        )
        return await builder.create_2nd_agreement(start_date=start_date, end_date=end_date)
