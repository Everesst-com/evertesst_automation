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


def strip_event_version(event_name: str) -> str:
    """Strip a trailing version suffix like 'V1'/'V2' from an event name.

    E.g. 'SomeEventV2' -> 'SomeEvent'. Only strips a trailing 'V' followed by
    digits with no separator; leaves everything else untouched.
    """
    return re.sub(r'V\d+$', '', event_name)

def pick_topic_address(channels: dict) -> str:
    """Pick the best channel address: prefer versioned ones (ending in -vN), else take the first."""
    versioned = {k: v for k, v in channels.items() if re.search(r'-v\d+$', v.get('address', ''))}
    source = versioned if versioned else channels
    return next(iter(source.values()), {}).get('address', '')

def get_major_from_event_version(event_version) -> int | None:
    """Extract the major number from an event-version like '3.0.0' -> 3.
    Returns None if the value is empty or does not start with a number.
    """
    match = re.match(r'\s*v?(\d+)', str(event_version))
    return int(match.group(1)) if match else None

def check_event_version(message: dict, message_key: str, filepath: str) -> None:
    """Warn if headers.properties.event-version.const does not match the major
    version in the filename (e.g. 'some-event-v3.yaml' expects major 3)
    Prints a warning for a mismatch or when the version cannot be found; never raises.
    Files without a '-vN' suffix in their name are not checked.
    """
    filename = os.path.basename(filepath)
    expected_major = get_version_from_filename(filename)
    if expected_major == 0:
        return

    try:
        event_version = message['headers']['properties']['event-version']['const']
    except (KeyError, TypeError):
        event_version = None

    if event_version is None:
        print(f"Warning: event-version not found (or has no 'const') for message "
            f"'{message_key}' in {filename}")
        return
    print(f"Found event-version '{event_version}' for message '{message_key}' in {filename}")
    found_major = get_major_from_event_version(event_version)
    if found_major != expected_major:
        print(f"Warning: event-version mismatch for message '{message_key}' in {filename}: "
            f"expected major {expected_major}, found '{event_version}'")

def extract_events_from_file(filepath: str) -> list[tuple[str, str]]:
    """Extract (event_name, topic_address) pairs from a single YAML file.
    Supports two formats:
    - Format A: event name stored as a const under headers.properties.event-name.const
    - Format B: event name is the message key itself under components.messages
    For Format A messages, also checks that the event-version major matches the
    version in the filename and prints a warning if not (the event is still returned).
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
            check_event_version(message, message_key, filepath)
            if event_name and topic_address:
                results.append((event_name, topic_address))
            continue
        except (KeyError, TypeError):
            pass

        # Format B: message key itself is the event name
        if message_key and topic_address:
            results.append((message_key, topic_address))

    return results

def find_repo_root(start_dir: str) -> str:
    """Walk up from start_dir until a directory containing 'resources/api/pulsar'
    is found, and return that directory (the repo root).
    Falls back to start_dir if no such ancestor is found.
    """
    current = os.path.abspath(start_dir)
    while True:
        candidate = os.path.join(current, 'resources', 'api', 'pulsar')
        if os.path.isdir(candidate):
            return current
        parent = os.path.dirname(current)
        if parent == current:
            # Reached filesystem root without finding it
            return os.path.abspath(start_dir)
        current = parent

def render_supported_events_block(supported_events: dict[str, str], indent: str) -> str:
    """Render the supported_events dict as Python source, matching the given
    indentation (e.g. '    ' if it's a class attribute), with no trailing newline.
    """
    entry_indent = indent + "    "
    lines = [f"{indent}supported_events = {{"]
    for event_name, topic in sorted(supported_events.items()):
        lines.append(f'{entry_indent}"{event_name}": "{topic}",')
    lines.append(f"{indent}}}")
    return "\n".join(lines)

def write_supported_events(supported_events: dict[str, str], output_path: str) -> None:
    """Replace only the supported_events = {...} block inside output_path,
    leaving the rest of the file's content untouched.
    Raises FileNotFoundError if output_path doesn't exist yet, and ValueError
    if an existing supported_events block can't be found in it.
    """
    if not os.path.isfile(output_path):
        raise FileNotFoundError(
            f"{output_path} does not exist. Create it with a supported_events "
            f"dict first, then re-run this script."
        )

    with open(output_path, 'r', encoding='utf-8') as f:
        content = f.read()

    pattern = re.compile(r'(?P<indent>[ \t]*)supported_events\s*=\s*\{.*?\n(?P=indent)\}', re.DOTALL)
    match = pattern.search(content)
    if not match:
        raise ValueError(
            f"Could not find a 'supported_events = {{...}}' block in {output_path}."
        )

    new_block = render_supported_events_block(supported_events, match.group('indent'))
    new_content = pattern.sub(lambda m: new_block, content, count=1)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(new_content)

def main():
    """Main function to process YAML files and write supported events to pulsar_events.py."""
    folder = os.path.dirname(os.path.abspath(__file__))

    highest_version_files = get_highest_version_files(folder)

    supported_events: dict[str, str] = {}
    for filepath in sorted(highest_version_files):
        try:
            pairs = extract_events_from_file(filepath)
            for event_name, topic in pairs:
                supported_events[strip_event_version(event_name)] = topic
        except Exception as e:
            print(f"Warning: could not parse {os.path.basename(filepath)}: {e}")

    repo_root = find_repo_root(folder)
    output_path = os.path.join(repo_root, 'resources', 'api', 'pulsar', 'pulsar_events.py')

    write_supported_events(supported_events, output_path)
    print(f"Wrote {len(supported_events)} events to {output_path}")

if __name__ == "__main__":
    main()
