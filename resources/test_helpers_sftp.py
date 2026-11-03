import asyncio
import logging
import stat
import time

import paramiko

from resources.config.loader import ConfigLoader

logger = logging.getLogger(__name__)


def _wait_for_files(
    host: str,
    port: int,
    username: str,
    password: str,
    directory: str,
    timeout: float,
    poll_interval: float,
) -> list[str]:
    ssh_client = paramiko.SSHClient()
    ssh_client.load_system_host_keys()
    ssh_client.set_missing_host_key_policy(paramiko.RejectPolicy())

    try:
        ssh_client.connect(
            hostname=host,
            port=port,
            username=username,
            password=password,
            timeout=10,
            banner_timeout=10,
            auth_timeout=10,
        )
        sftp_client = ssh_client.open_sftp()
        try:
            deadline = time.monotonic() + timeout
            while True:
                files = [
                    entry.filename
                    for entry in sftp_client.listdir_attr(directory)
                    if entry.st_mode is not None and stat.S_ISREG(entry.st_mode)
                ]
                if files:
                    return files

                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise AssertionError(
                        f"No files arrived in SFTP directory '{directory}' "
                        f"within {timeout:g} seconds"
                    )
                time.sleep(min(poll_interval, remaining))
        finally:
            sftp_client.close()
    finally:
        ssh_client.close()


async def check_sftp_folder_contains_files(
    application_part: str,
    env: str,
    timeout: float = 60,
    poll_interval: float = 2,
) -> list[str]:
    """Wait until the configured SFTP directory for an application has a file."""
    if timeout <= 0:
        raise ValueError("timeout must be greater than zero")
    if poll_interval <= 0:
        raise ValueError("poll_interval must be greater than zero")

    config = ConfigLoader().load(env)
    sftp_config = config.get("sftp", {})
    directories = sftp_config.get("directories", {})
    normalized_part = application_part.strip().casefold()
    directory = next(
        (
            path
            for part, path in directories.items()
            if part.casefold() == normalized_part
        ),
        None,
    )
    if directory is None:
        available_parts = ", ".join(sorted(directories)) or "(none configured)"
        raise ValueError(
            f"No SFTP directory configured for application part "
            f"'{application_part}'. Configured parts: {available_parts}"
        )

    required_settings = ("host", "username", "password")
    missing_settings = [
        setting
        for setting in required_settings
        if not sftp_config.get(setting)
    ]
    if missing_settings:
        raise ValueError(
            "Missing SFTP configuration: " + ", ".join(missing_settings)
        )

    files = await asyncio.to_thread(
        _wait_for_files,
        sftp_config["host"],
        int(sftp_config.get("port", 22)),
        sftp_config["username"],
        sftp_config["password"],
        directory,
        timeout,
        poll_interval,
    )
    logger.info(
        "Found %d file(s) in SFTP directory '%s' for '%s'",
        len(files),
        directory,
        application_part,
    )
    return files
