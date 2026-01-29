import logging
from typing import Optional, Dict, Any, List

logger = logging.getLogger(__name__)

def find_event_in_payloads(event_payloads: List[Dict], event_type: str, entity_id: str, id_field: Optional[str] = None) -> Dict:
    """
    Find a specific event in a list of events.
    
    Args:
        event_payloads: List of event payloads
        event_type: Type of event to find
        entity_id: ID of the entity
        id_field: Optional field name for the entity ID
        
    Returns:
        The found event or None
    """
    logger.info(f'Searching for event_type: {event_type}, entity_id: {entity_id}, id_field: {id_field}')
    # Determine the ID field name based on event type
    if id_field is None:
        if "Person" in event_type:
            id_field = "personId"
        elif "Company" in event_type and "CompanyCar" not in event_type:
            id_field = "companyId"
        elif "CompanyCar" in event_type:
            id_field = "companyCarId"
        elif "Agreement" in event_type or "agreement" in event_type.lower():
            id_field = "agreementEssReference"
        else:
            raise ValueError(f"Cannot deduce id_field for event_type '{event_type}'. Please provide id_field parameter.")
    
    return next((e for e in event_payloads 
                if e["@type"] == event_type 
                and e.get(id_field) == entity_id), None)