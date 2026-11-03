import json
import logging
from typing import Any, Dict, Optional, List

from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.services.wage_finalization_component import service as WageFinalizationComponent
from resources.services.wage_determination_testsupport_component import service as WageDeterminationService
from resources.services.wage_document_component import service as WageDocumentService
from resources.services.todo_service import service as TodoService
from resources.services.fiscal_declaration_service import service as FiscalDeclarationService
from resources.services.financial_allocation_service import service as fas_service
from resources.services.settlement_service import service as SettlementService
from resources.services.employer_social_security_public_event_publishing_component import service as PublicEventPublishingService
from resources.services.employer_social_security_integration_event_publishing_component import service as IntegrationEventService
from resources.utils.json_helpers import convert_payload_to_dict
from resources.api.decode_payload import decode_payload

logger = logging.getLogger(__name__)


class EventsWorkflow:
    """Workflow for events."""

    def __init__(self, client):
        """Initialize workflow with client."""
        self.client = client
        self.ee_service = EmployerEmployeeService
        self.wf_service = WageFinalizationComponent
        self.wd_service = WageDeterminationService
        self.wage_doc_service = WageDocumentService
        self.todo_service = TodoService
        self.fd_service = FiscalDeclarationService
        self.fa_service = fas_service
        self.settlement_service = SettlementService
        self.employer_ssp_service = PublicEventPublishingService
        self.employer_ssi_service = IntegrationEventService

    @staticmethod
    def _parse_json_field(field: Any) -> Any:
        """Parse a field that might be a JSON string or already a dict."""
        return json.loads(field) if isinstance(field, str) else field

    async def get_wage_calculation_public_events(
        self, wage_calculation_id: Optional[str] = None, event_type: Optional[str] = None, max_results: Optional[int] = None
    ) -> List[Dict]:
        """Get wage calculation event data, optionally filtered by event type."""
        logger.info(f"Fetching wage calculation events for {wage_calculation_id}")

        response = await self.wd_service.test_support.events.publicevents.get(
            self.client, max_amount_of_results=max_results
        )
        if response.status != 200:
            logger.error(f"Failed to fetch wage document events: {response.status} - {response.body}")
            return []

        events = []
        for obj in response.body:
            try:
                if isinstance(obj, dict):
                    payload = convert_payload_to_dict(obj["payload"])
                else:
                    payload = decode_payload(obj["payload"])
            except ValueError as e:
                logger.warning(f"Failed to parse as JSON: {str(e)}")
                payload = decode_payload(obj["payload"])

            logger.info(f"Parsed payload: {payload}")
            if payload is None:
                continue  # Skip events with no payload
            if wage_calculation_id and payload.get("wageCalculationId") != wage_calculation_id:
                continue
            if event_type and payload.get("@type") != event_type:
                continue

            logger.debug(f"Parsed payload: {payload}")
            events.append({
                "sequence": obj["sequence"],
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": payload,
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} events for wageCalculationId: {wage_calculation_id}")
        return events

    async def get_employer_social_security_public_events(
        self, event_type: Optional[str] = "ALL_EVENTS", max_results: Optional[int] = None
    ) -> List[Dict]:
        """Get employer social security public event data, optionally filtered by event type."""
        logger.info("Fetching employer social security public events")

        response = await self.employer_ssp_service.test_support.events.publicevents.get(
            self.client, event_type=event_type, max_amount_of_results=max_results
        )

        events = []
        for obj in response.body:
            try:
                if isinstance(obj, dict):
                    payload = convert_payload_to_dict(obj["payload"])
                else:
                    payload = decode_payload(obj["payload"])
            except ValueError as e:
                logger.warning(f"Failed to decode payload, attempting to parse as JSON: {str(e)}")
                payload = convert_payload_to_dict(obj["payload"])

            logger.debug(f"Parsed payload: {payload}")
            events.append({
                "sequence": obj["sequence"],
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": payload,
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} public events for event type: {event_type}")
        return events

    async def get_employer_social_security_integration_events(
        self, event_type: Optional[str] = "DEFAULT", max_results: Optional[int] = None
    ) -> List[Dict]:
        """Get employer social security integration event data, optionally filtered by event type."""
        logger.info("Fetching employer social security integration events")

        response = await self.employer_ssi_service.test_support.integration_event.get(
            self.client, event_type=event_type, max_amount_of_results=max_results
        )

        events = []
        for obj in response.body:
            try:
                if isinstance(obj, dict):
                    payload = convert_payload_to_dict(obj["payload"])
                else:
                    payload = decode_payload(obj["payload"])
            except ValueError as e:
                logger.warning(f"Failed to decode payload, attempting to parse as JSON: {str(e)}")
                payload = convert_payload_to_dict(obj["payload"])

            logger.debug(f"Parsed payload: {payload}")
            events.append({
                "sequence": obj["sequence"],
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": payload,
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} integration events for event type: {event_type}")
        return events

    async def get_wage_document_public_events(
        self, topic_name: Optional[str] = None, max_results: Optional[int] = None
    ) -> List[Dict]:
        """Get wage document event data, optionally filtered by event type."""

        logger.info(f"Fetching wage document events for topic: {topic_name}")

        response = await self.wage_doc_service.test_support.public_events.get(
            self.client, topic_name=topic_name, max_amount_of_results=max_results
        )
        if response.status != 200:
            logger.error(f"Failed to fetch wage document events: {response.status} - {response.body}")
            return []

        events = []
        for obj in response.body:
            logger.info(f"Processing event: {obj}")
            try:
                if isinstance(obj, dict):
                    payload = convert_payload_to_dict(obj["payload"])
                else:
                    payload = decode_payload(obj["payload"])
            except KeyError as e:
                logger.error(f"Missing expected key in event object: {str(e)} - Event data: {obj}")
                payload = None
            except ValueError as e:
                logger.warning(f"Failed to decode payload, attempting to parse as JSON: {str(e)}")
                payload = convert_payload_to_dict(obj["payload"])

            logger.debug(f"Parsed payload: {payload}")
            events.append({
                "sequence": obj["sequence"],
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": payload,
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} wage document events for topic: {topic_name}")
        return events

    async def get_todo_public_events(
        self, max_results: Optional[int] = None
    ) -> List[Dict]:
        """Get TODO event data, optionally filtered by event type."""
        logger.info("Fetching TODO events")

        response = await self.todo_service.test_support.public_events.get(
            self.client, max_amount_of_results=max_results
        )

        events = []
        for obj in response.body:
            try:
                if isinstance(obj, dict):
                    payload = convert_payload_to_dict(obj["payload"])
                else:
                    payload = decode_payload(obj["payload"])
            except KeyError as e:
                logger.error(f"Missing expected key in event object: {str(e)} - Event data: {obj}")
                payload = None
            except ValueError as e:
                logger.warning(f"Failed to decode payload, attempting to parse as JSON: {str(e)}")
                payload = convert_payload_to_dict(obj["payload"])

            logger.debug(f"Parsed payload: {payload}")
            events.append({
                "sequence": obj["sequence"],
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": payload,
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} TODO events")
        return events

    async def get_all_todo_events(self, company_id:str) -> List[Dict]:
        """Get all TODO event data for a specific company."""
        logger.info(f"Fetching all TODO events for company_id: {company_id}")
        events:list[Dict] = []
        wage_todo_events = await TodoService.v1.wage_todos.get(client=self.client, company_id=company_id)
        for obj in wage_todo_events.body:
            events.append({
                "todoId": obj["todoId"],
                "companyEssReference": obj["companyEssReference"],
                "todoDefinitionEssReference": obj["todoDefinitionEssReference"],
                "creationTime": obj["creationTime"],
                "startDate": obj["startDate"],
                "endDate": obj["endDate"],
                "domainOfOrigin": obj["domainOfOrigin"],
                "domainOfResolution": obj["domainOfResolution"],
                "subDomainOfResolution": obj["subDomainOfResolution"],
                "errorDescription": obj["errorDescription"],
                "solutionDescription": obj["solutionDescription"],
            })

        fiscal_todo_events = await TodoService.v1.fiscal_todos.get(client=self.client, company_id=company_id)
        for obj in fiscal_todo_events.body:
            events.append({
                "todoId": obj["todoId"],
                "companyEssReference": obj["companyEssReference"],
                "todoDefinitionEssReference": obj["todoDefinitionEssReference"],
                "creationTime": obj["creationTime"],
                "startDate": obj["startDate"],
                "endDate": obj["endDate"],
                "domainOfOrigin": obj["domainOfOrigin"],
                "domainOfResolution": obj["domainOfResolution"],
                "subDomainOfResolution": obj["subDomainOfResolution"],
                "errorDescription": obj["errorDescription"],
                "solutionDescription": obj["solutionDescription"],
            })
        return events

    async def get_fiscal_declaration_public_events(
        self
    ) -> List[Dict]:
        """Get fiscal declaration event data, optionally filtered by event type."""
        logger.info("Fetching fiscal declaration events")

        response = await self.fd_service.test_support.events.public.get_get_all_public_events(client=self.client)

        events = []
        for obj in response.body:
            try:
                if isinstance(obj, dict):
                    payload = convert_payload_to_dict(obj["payload"])
                else:
                    payload = decode_payload(obj["payload"])
            except ValueError as e:
                logger.warning(f"Failed to decode payload, attempting to parse as JSON: {str(e)}")
                payload = convert_payload_to_dict(obj["payload"])

            logger.debug(f"Parsed payload: {payload}")
            events.append({
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": payload,
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} fiscal declaration events")
        return events

    async def get_financial_allocation_services_events(self, topic_name: Optional[str]= None):
        """
        Get financial allocation events
        """
        response = await fas_service.test_support.public_events.get(client=self.client, topic_name=topic_name)
        events = []
        for obj in response.body:
            try:
                payload = decode_payload(obj["payload"])
            except ValueError as e:
                logger.warning(f"Failed to decode payload, attempting to parse as JSON: {str(e)}")
                payload = self._parse_json_field(obj["payload"])

            logger.debug(f"Parsed payload: {payload}")
            events.append({
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": payload,
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} fiscal allocation events")
        return events

    async def get_input_validation_public_events(
        self, topic: Optional[str] = None, max_results: Optional[int] = None
    ) -> List[Dict]:
        """Get input validation event data, optionally filtered by event type."""
        logger.info("Fetching input validation events")

        if topic:
            response = await self.ee_service.test_support.public_events.get(
                self.client, topic=topic, max_amount_of_results=max_results
            )
        else:
            response = await self.ee_service.test_support.public_events.get(
                self.client, max_amount_of_results=max_results
            )

        events = []
        for obj in response.body:
            try:
                if isinstance(obj, dict):
                    payload = convert_payload_to_dict(obj["payload"])
                else:
                    payload = decode_payload(obj["payload"])
            except ValueError as e:
                logger.warning(f"Failed to decode payload, attempting to parse as JSON: {str(e)}")
                payload = convert_payload_to_dict(obj["payload"])

            logger.debug(f"Parsed payload: {payload}")
            events.append({
                "id": obj["id"],
                "sequence": obj["sequence"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": payload,
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} input validation events for topic: {topic}")
        return events

    async def get_settlement_public_events(
        self, max_results: Optional[int] = None
    ) -> List[Dict]:
        """Get settlement event data, optionally filtered by event type."""
        logger.info("Fetching settlement events")

        response = await self.settlement_service.test_support.public_events.get(
            self.client, max_amount_of_results=max_results
        )

        events = []
        for obj in response.body:
            try:
                if isinstance(obj, dict):
                    payload = convert_payload_to_dict(obj["payload"])
                else:
                    payload = decode_payload(obj["payload"])
            except ValueError as e:
                logger.warning(f"Failed to decode payload, attempting to parse as JSON: {str(e)}")
                payload = convert_payload_to_dict(obj["payload"])

            logger.debug(f"Parsed payload: {payload}")
            events.append({
                "sequence": obj["sequence"],
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": payload,
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} settlement events")
        return events
