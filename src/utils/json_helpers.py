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
