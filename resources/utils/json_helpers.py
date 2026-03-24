import json


def find_object_by_key_value(obj, target_key, target_value):
    """
    Recursively search for the first object (dict) that contains
    the target_key with the specified target_value.
    """
    if not isinstance(obj, (dict, list)):
        return None

    if isinstance(obj, dict):
        if target_key in obj and obj[target_key] == target_value:
            return obj

        for key, value in obj.items():
            result = find_object_by_key_value(value, target_key, target_value)
            if result is not None:
                return result

    elif isinstance(obj, list):
        for item in obj:
            result = find_object_by_key_value(item, target_key, target_value)
            if result is not None:
                return result

    return None


def find_object_by_key(obj, target_key):
    """
    Look for the key in the dictionary.
    If it's an array, return the first element.
    """
    if isinstance(obj, dict) and target_key in obj:
        records = obj[target_key]
        if isinstance(records, list) and len(records) > 0:
            return records[0]
    return None

def convert_payload_to_dict(payload):
    """
    Convert the payload received from the public events to a dictionary.
    """
    # The payload is usually a string representation of a JSON object.
    # Examples we want to support:
    # 1) A raw dict/list -> return as-is
    # 2) A JSON string: '{"a":1}' -> json.loads -> dict
    # 3) A quoted JSON string where inner quotes are escaped:
    #    "{\"a\":1}" -> json.loads -> returns a string -> json.loads -> dict
    import json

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


def find_objects_by_key(obj, target_key):
    """Recursively collect all values for a given key anywhere in a nested dict/list.

    This complements find_object_by_key_value() which returns only the first match.

    Args:
        obj: The object to search (dict/list)
        target_key: Key name to collect values for

    Returns:
        List of values found for target_key (could include dicts, lists, scalars)
    """
    found = []

    if isinstance(obj, dict):
        for key, value in obj.items():
            if key == target_key:
                found.append(value)
            found.extend(find_objects_by_key(value, target_key))
    elif isinstance(obj, list):
        for item in obj:
            found.extend(find_objects_by_key(item, target_key))

    return found
