from typing import Optional, Dict, Literal
from libraries import personV2, companyV2

class OnboardingBuilder:
    """
    A class to build the onboarding process for a company with a person.
    """
    def __init__(self,
        client,
        company_ess_reference: str,
        person_ess_reference: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        validate_responses: bool = True,
        transferred_employer_target_group_deductions: Optional[Dict] = None,
        order_automatically: bool = False,
        person_id: Optional[str] = None,
        postal_code: Optional[str] = None,
        with_partner: bool = False,
        date_of_birth: Optional[str] = None,
        ssin: Optional[str] = None,
        age_category: Optional[Literal["youth", "senior"]] = None
    ):
        self.client = client
        self.companyBuilder = companyV2.CompanyV2(
            client=client,
            company_ess_reference=company_ess_reference,
            start_date=start_date,
            end_date=end_date,
            validate_responses=validate_responses,
            transferred_employer_target_group_deductions=transferred_employer_target_group_deductions,
            order_automatically=order_automatically
        )
        self.person_id = person_id
        self.postal_code = postal_code
        self.with_partner = with_partner
        self.date_of_birth = date_of_birth
        self.ssin = ssin
        self.age_category = age_category
        self.person_ess_reference = person_ess_reference

    async def build(self):
        """
        Build the onboarding process
        """
        await self.companyBuilder.create_onboarding_with_person(person_ess_reference=self.person_ess_reference)
        await self.companyBuilder.create_company()
        await self.companyBuilder.create_person_onboarding(person_ess_reference=self.person_ess_reference)
        company_id = self.companyBuilder.company_id
        await self.companyBuilder.create_social_security_employer()
        await self.companyBuilder.create_employer_target_group_deductions()
        # Create the person
        personBuilder = personV2.PersonV2(
            client=self.client,
            person_ess_reference=self.person_ess_reference,
            company_id=company_id,
            with_partner=self.with_partner,
            postal_code=self.postal_code,
            date_of_birth=self.date_of_birth,
            ssin=self.ssin,
            age_category=self.age_category
        )
        person_data = await personBuilder.build()
        await self.companyBuilder.finish_person_onboarding(person_ess_reference=self.person_ess_reference)
        await self.companyBuilder.finish()
        await self.companyBuilder.approve()
        await self.companyBuilder.create_contract()
        await self.companyBuilder.create_employer_target_group_deduction_rights()
        company_data = {
            "onboarding_id": self.companyBuilder.onboarding_id,
            "company_id": self.companyBuilder.company_id,
            "contract_data": self.companyBuilder.contract_data,
            "company_ess_reference": self.companyBuilder.company_ess_reference,
            "contract_ess_reference": self.companyBuilder.contract_ess_reference,
            "start_date": self.companyBuilder.start_date,
            "end_date": self.companyBuilder.end_date,
            "employer_target_group_deduction_rights": self.companyBuilder.employer_target_group_deduction_rights,
            "skipped": self.companyBuilder.skipped_steps if self.companyBuilder.skip_if_exists else []
        }

        return {
            "company": company_data,
            "person": person_data
        }
