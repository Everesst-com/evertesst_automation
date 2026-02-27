import logging
logger = logging.getLogger(__name__)

class CliData:
    def __init__(self):
        self.client = None
        self.company: dict = {}
        self.person: dict = {}
        self.agreement: dict = {}
        self.env:str = "test"
            
    def set_client(self, client):
        self.client = client
    
    def get_client(self):
        return self.client
    
    def set_company(self, company_data: dict):
        self.company = company_data
    
    def get_company(self) -> dict:
        return self.company
    
    def set_person(self, person_data: dict):
        self.person = person_data
    
    def get_person(self) -> dict:
        return self.person
    
    def set_agreement(self, agreement_data: dict):
        self.agreement = agreement_data
    
    def get_agreement(self) -> dict:
        return self.agreement

    async def Init_client(self):
        import resources.robot_client
        client = await resources.robot_client.init_client(self.env, use_mock=False)
        self.set_client(client)
        logger.info("Client initialized and stored")