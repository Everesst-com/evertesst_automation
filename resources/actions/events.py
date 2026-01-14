import asyncio
import json
import logging
from typing import Any, Dict, Optional, List

from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.services.wage_finalization_component import service as WageFinalizationService
from resources.services.wage_determination_testsupport_component import service as WageDeterminationService
from resources.services.employer_social_security_public_event_publishing_component import service as EmployerSocialSecurityPublicEventPublishingService
from resources.services.employer_social_security_integration_event_publishing_component import service as EmployerSocialSecurityIntegrationEventPublishingService

logger = logging.getLogger(__name__)


class EventsWorkflow:
    """Workflow for events."""

    def __init__(self, client):
        """Initialize workflow with client. Services are loaded on-demand."""
        self.client = client
        self.ee_service = EmployerEmployeeService
        self.wf_service = WageFinalizationService
        self.wd_service = WageDeterminationService
        self.essp_service = EmployerSocialSecurityPublicEventPublishingService
        self.essi_service = EmployerSocialSecurityIntegrationEventPublishingService

    @staticmethod
    def _parse_json_field(field: Any) -> Any:
        """Parse a field that might be a JSON string or already a dict."""
        return json.loads(field) if isinstance(field, str) else field

    async def get_wage_calculation_public_events(
        self, wage_calculation_id: str, event_type: Optional[str] = None, max_results: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Get wage calculation event data, optionally filtered by event type."""
        logger.info(f"Fetching wage calculation events for {wage_calculation_id}")

        response = await self.wd_service.test_support.events.publicevents.get(
            self.client, max_amount_of_results=max_results
        )

        events = []
        for obj in response.body:
            payload = self._parse_json_field(obj["payload"])
            if payload.get("wageCalculationId") == wage_calculation_id:
                if event_type and payload.get("@type") != event_type:
                    continue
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
    ) -> List[Dict[str, Any]]:
        """Get employer social security public event data, optionally filtered by event type."""
        logger.info(f"Fetching employer social security public events")

        response = await self.essp_service.test_support.events.publicevents.get(
            self.client, event_type=event_type, max_amount_of_results=max_results
        )

        events = []
        for obj in response.body:
            events.append({
                "sequence": obj["sequence"],
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": self._parse_json_field(obj["payload"]),
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} public events for event type: {event_type}")
        return events
    
    async def get_employer_social_security_integration_events(
        self, event_type: Optional[str] = "DEFAULT", max_results: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Get employer social security integration event data, optionally filtered by event type."""
        logger.info(f"Fetching employer social security integration events")

        response = await self.essi_service.test_support.events.publicevents.get(
            self.client, event_type=event_type, max_amount_of_results=max_results
        )

        events = []
        for obj in response.body:
            events.append({
                "sequence": obj["sequence"],
                "id": obj["id"],
                "metadata": self._parse_json_field(obj["metadata"]),
                "payload": self._parse_json_field(obj["payload"]),
                "messageKey": obj["messageKey"],
                "topic": obj["topic"],
            })

        logger.info(f"Found {len(events)} integration events for event type: {event_type}")
        return events