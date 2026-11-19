import logging
import json
from typing import Any, List, Mapping, Optional
logger = logging.getLogger(__name__)

def find_object_by_key_value(obj, target_key, target_value) -> dict:
    """
    Recursively search for the first object (dict) that contains
    the target_key with the specified target_value.
    """
    logger.debug(f"Trying to find key:{target_key} and value: {target_value} in {obj}")
    if not isinstance(obj, (dict, list)):
        return {}

    if isinstance(obj, dict):
        if target_key in obj and obj[target_key] == target_value:
            return obj

        for key, value in obj.items():
            logger.debug(f"checking: value: {value} and key: {key}")
            result = find_object_by_key_value(value, target_key, target_value)
            if result:
                return result

    elif isinstance(obj, list):
        for item in obj:
            result = find_object_by_key_value(item, target_key, target_value)
            if result:
                return result

    return {}

def is_key_found(obj:dict, target_key) -> bool:
    """
    Helper to determin if a key exists in a dict
    """
    result = find_object_by_key(obj, target_key)
    if result is not None:
        return True
    return False

def get_basic_wage_amount(wages: Mapping[str, Any]) -> Optional[Any]:
    """
    Return the amount from the first element of the basic-wage concept.

    The wage concept can be nested anywhere in ``wages``.  Its identifying
    dictionary has ``"@type": "BasicWageWageConcept"`` and contains a
    ``wageElements`` list whose first element contains ``amount``.

    ``None`` is returned when the concept or its first wage element is absent.
    """
    if not isinstance(wages, Mapping):
        raise TypeError(f"wages must be a mapping, got {type(wages)!r}")

    def find_amount(value: Any) -> Optional[Any]:
        if isinstance(value, Mapping):
            if (
                value.get("@type", value.get("@Type"))
                == "BasicWageWageConcept"
                and isinstance(value.get("wageElements"), list)
                and value["wageElements"]
                and isinstance(value["wageElements"][0], Mapping)
            ):
                return value["wageElements"][0].get("amount")

            for nested_value in value.values():
                amount = find_amount(nested_value)
                if amount is not None:
                    return amount

        elif isinstance(value, list):
            for item in value:
                amount = find_amount(item)
                if amount is not None:
                    return amount

        return None

    return find_amount(wages)

def filter_last_wage_calculation(events: List[dict], wage_period_end_date: str) -> List[dict]:
    """
    This will filter the WageCalculationCalculated events for the last wage calculation on date wage_period_end_date
    """
    logger.info(f"Filtering events for wage_period_end_date: {wage_period_end_date}")
    matching = [
        e for e in events
        if e["payload"]["wagePeriod"]["endDate"] == wage_period_end_date
    ]
    logger.info(f"Found {len(matching)} matching events")
    if not matching:
        return [{}]
    return [max(matching, key=lambda e: e["payload"]["wageCalculationTimestamp"])]


def find_in_dictionary(dictionary, searchString) -> List:
    """
    Recursively search for keys in a dictionary whose values contain the searchString.
    :param dictionary: The dictionary to search.
    :param searchString: The string to search for.
    :return: A list of keys where the searchString is found.
    """
    found_keys = []
    # Handle list: search each element that is a dict
    if isinstance(dictionary, list):
        for item in dictionary:
            if isinstance(item, dict):
                found_keys.extend(find_in_dictionary(item, searchString))
        return found_keys

    for key, val in dictionary.items():
        if isinstance(val, dict):  # If the value is a dictionary, search recursively
            found_keys.extend(find_in_dictionary(val, searchString))
        elif isinstance(val, list):  # If the value is a list, check each element
            if any(searchString in str(item) for item in val):
                found_keys.append(key)
        elif isinstance(val, str):  # If the value is a string, check directly
            if searchString in val:
                found_keys.append(key)

    return found_keys

def find_object_by_key(obj, target_key):
    """
    Recursively search obj (dict/list) for the first occurrence of target_key
    and return its value. Returns None if not found.
    """
    if isinstance(obj, dict):
        if target_key in obj:
            return obj[target_key]
        for value in obj.values():
            result = find_object_by_key(value, target_key)
            if result is not None:
                return result
    elif isinstance(obj, list):
        for item in obj:
            result = find_object_by_key(item, target_key)
            if result is not None:
                return result
    return None

def convert_payload_to_dict(payload):
    """
    Convert the payload received from the public events to a dictionary.
    """
    if payload is None:
        return None

    # The payload is usually a string representation of a JSON object.
    # Examples we want to support:
    # 1) A raw dict/list -> return as-is
    # 2) A JSON string: '{"a":1}' -> json.loads -> dict
    # 3) A quoted JSON string where inner quotes are escaped:
    #    "{\"a\":1}" -> json.loads -> returns a string -> json.loads -> dict
    
    # bytes -> decode
    if isinstance(payload, (bytes, bytearray)):
        payload = payload.decode("utf-8")

    # already a Python object
    if isinstance(payload, (dict, list)):
        return payload

    # If it's a string, try to parse it. We may need to json.loads twice
    if isinstance(payload, str):
        try:
            first = json.loads(payload)
        except json.JSONDecodeError:
            # If direct load fails, try to unescape common escapes and retry
            try:
                unescaped = payload.encode("utf-8").decode("unicode_escape")
                return json.loads(unescaped)
            except Exception as e:
                raise ValueError(f"Unable to decode JSON payload: {e}") from e

        # If the first load returned a string, it contains the inner JSON
        if isinstance(first, str):
            try:
                return json.loads(first)
            except json.JSONDecodeError as e:
                raise ValueError("Payload decoded to string but content is not valid JSON") from e

        # otherwise it's already the final object (dict, list, etc.)
        return first

    raise ValueError(f"Unsupported payload type: {type(payload)!r}")
