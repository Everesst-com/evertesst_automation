import os
import re
import yaml


def get_version_from_filename(filename: str) -> int:
    """Extract version number from filename like 'some-event-v2.yaml'."""
    match = re.search(r'-v(\d+)\.yaml$', filename)
    return int(match.group(1)) if match else 0


def get_base_name(filename: str) -> str:
    """Strip the version suffix to get the base name, e.g. 'some-event-v2.yaml' -> 'some-event'."""
    return re.sub(r'-v\d+\.yaml$', '', filename)


def get_highest_version_files(folder: str) -> list[str]:
    """For each base name group, return the path of the highest versioned file."""
    files = [f for f in os.listdir(folder) if f.endswith('.yaml')]

    groups: dict[str, tuple[int, str]] = {}
    for filename in files:
        base = get_base_name(filename)
        version = get_version_from_filename(filename)
        if base not in groups or version > groups[base][0]:
            groups[base] = (version, filename)

    return [os.path.join(folder, entry[1]) for entry in groups.values()]


def pick_topic_address(channels: dict) -> str:
    """Pick the best channel address: prefer versioned ones (ending in -vN), else take the first."""
    versioned = {k: v for k, v in channels.items() if re.search(r'-v\d+$', v.get('address', ''))}
    source = versioned if versioned else channels
    return next(iter(source.values()), {}).get('address', '')


def extract_events_from_file(filepath: str) -> list[tuple[str, str]]:
    """Extract (event_name, topic_address) pairs from a single YAML file.

    Supports two formats:
    - Format A: event name stored as a const under headers.properties.event-name.const
    - Format B: event name is the message key itself under components.messages
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)

    channels = data.get('channels', {})
    if not channels:
        return []

    topic_address = pick_topic_address(channels)
    messages = data.get('components', {}).get('messages', {})
    results = []

    for message_key, message in messages.items():
        # Format A: event-name explicitly set as a const in headers
        try:
            event_name = message['headers']['properties']['event-name']['const']
            if event_name and topic_address:
                results.append((event_name, topic_address))
            continue
        except (KeyError, TypeError):
            pass

        # Format B: message key itself is the event name
        if message_key and topic_address:
            results.append((message_key, topic_address))

    return results


def main():
    """Main function to process YAML files and print supported events."""
    folder = os.path.dirname(os.path.abspath(__file__))

    highest_version_files = get_highest_version_files(folder)

    supported_events: dict[str, str] = {}
    for filepath in sorted(highest_version_files):
        try:
            pairs = extract_events_from_file(filepath)
            for event_name, topic in pairs:
                supported_events[event_name] = topic
        except Exception as e:
            print(f"Warning: could not parse {os.path.basename(filepath)}: {e}")

    print("\nsupported_events = {")
    for event_name, topic in sorted(supported_events.items()):
        print(f'    "{event_name}": "{topic}",')
    print("}")


if __name__ == "__main__":
    main()
