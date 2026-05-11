from typing import Dict, List

def get_topics() -> List[str]:
    """
    will return the topics
    """
    return [
    "individual-account-v1",
    "employment-certificate-v1",
    "individual-account-v1",
    "individual-account-v2",
    "payslip-v1",
    "payslip-v2",
    "remuneration-slip-v1",
    "remuneration-slip-v2",
    "vacation-certificate-current-service-year-v1",
    "vacation-certificate-previous-service-year-v1",
]

async def get_unique_events(
    events: List[Dict],
    reference:str,
    reference_type:str = "person"
) -> List:
    """
    Get unique events filtered by reference.
    
    Args:
        events: List of event dictionaries
        reference: ESS reference to filter by
        reference_type: Either "person" or "company"
    """
    unique_events = set()
    metadata_key = f"{reference_type}-ess-reference"
    payload_key_info = f"{reference_type}Information"
    payload_key_ref = f"{reference_type}EssReference"

    for event in events:
        ref_metadata = event["metadata"].get(metadata_key)
        ref_payload_info = event["payload"].get(payload_key_info, {}).get("essReference")
        ref_payload_ref = event["payload"].get(payload_key_ref)
        ref = ref_metadata or ref_payload_info or ref_payload_ref

        if ref != reference:
            continue

        topic = event["topic"]
        event_version = event["metadata"].get("event-version")
        event_name = event["metadata"].get("event.name")

        event_key = (topic, event_name, event_version)
        if event_key not in unique_events:
            unique_events.add(event_key)

    # Sort by event_name and topic before returning
    sorted_events = sorted(unique_events, key=lambda x: (x[1], x[0]))
    return sorted_events
