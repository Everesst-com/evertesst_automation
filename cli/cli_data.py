from datetime import datetime, timezone
from dateutil.relativedelta import relativedelta

import logging
logger = logging.getLogger(__name__)

class CliData:
    def __init__(self):
        self.client = None
        self.company: dict = {}
        self.person: dict = {}
        self.agreement: dict = {}
        self.env:str = "test"
        self.global_start_date:str = self.get_date(month=1, day=1)
        self.finalization_group:str = 'FG-1'
        self.nature_of_work:str = 'WHITE_COLLAR'
        self.console = None

    def set_client(self, client):
        """Store the PulsarClient instance for later use."""
        self.client = client

    def get_client(self):
        """Retrieve the stored PulsarClient instance."""
        return self.client

    def set_company(self, company_data: dict):
        """Store company data."""
        self.company = company_data
        self.person = {}
        self.agreement = {}

    def get_company(self) -> dict:
        """Get the stored company data."""
        return self.company

    def set_person(self, person_data: dict):
        """Store person data."""
        self.person = person_data
        self.agreement = {}

    def get_person(self) -> dict:
        """Get the stored person data."""
        return self.person

    def set_agreement(self, agreement_data: dict):
        """Store agreement data."""
        self.agreement = agreement_data

    def get_agreement(self) -> dict:
        """Get the stored agreement data."""
        return self.agreement

    def set_console(self, console):
        """Store the console instance for later use."""
        self.console = console

    async def Init_client(self):
        """Initialize the APIClient and store it."""
        import resources.robot_client
        client = await resources.robot_client.init_client(self.env, use_mock=False)
        self.set_client(client)
        logger.info("Client initialized and stored")

    def get_date(self, year: int = None, month: int = None, day: int = None,
        years: int = None, months: int = None, days: int = None) -> str:
        """Helper to create date objects.
        
        Args:
            year: Absolute year value
            month: Absolute month value
            day: Absolute day value
            years: Relative years offset
            months: Relative months offset
            days: Relative days offset
        """
        now = datetime.now(timezone.utc)

        delta_kwargs = {}
        if year is not None:
            delta_kwargs['year'] = year
        if month is not None:
            delta_kwargs['month'] = month
        if day is not None:
            delta_kwargs['day'] = day
        if years is not None:
            delta_kwargs['years'] = years
        if months is not None:
            delta_kwargs['months'] = months
        if days is not None:
            delta_kwargs['days'] = days

        delta = relativedelta(**delta_kwargs)
        new_date = now + delta
        formatted_date = new_date.strftime("%Y-%m-%d")

        return formatted_date
