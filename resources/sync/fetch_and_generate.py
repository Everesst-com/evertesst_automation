import os
import logging
from pathlib import Path
from resources.config.loader import config_loader
from resources.sync.fetch import fetch_specs_from_listing
from resources.sync.generate import generate_client

logger = logging.getLogger(__name__)


def run_fetch_and_generate(
    env: str | None = None,
    spec_dir: str | Path = "specs",
    service_dir: str | Path = "service",
    service_name: str | None = None,
) -> list[Path]:
    """
    Fetch OpenAPI specs from a listing page (base_url) and generate client modules.
    Can be run manually: python -m src.sync.fetch_and_generate [--env dev]

    Args:
        env: Environment key from config.yaml (optional)
        spec_dir: Where to store downloaded specs
        service_dir: Where to store generated client files
        service_name: Optional. Only fetch/generate this service if provided

    Returns:
        List of generated client file paths
    """
    cfg = config_loader.load(env)
    base_url = cfg.get("base_url")
    if not base_url:
        raise ValueError("Missing 'base_url' in configuration.")

    spec_dir = Path(spec_dir)
    service_dir = Path(service_dir)
    spec_dir.mkdir(parents=True, exist_ok=True)
    service_dir.mkdir(parents=True, exist_ok=True)

    if service_name:
        logger.info(
            f"Fetching OpenAPI spec for service '{service_name}' from {base_url}"
        )
        saved_specs = fetch_specs_from_listing(
            base_url, out_dir=spec_dir, service_name=service_name
        )
    else:
        logger.info(f"Fetching OpenAPI specs for all services from {base_url}")
        saved_specs = fetch_specs_from_listing(base_url, out_dir=spec_dir)

    if not saved_specs:
        logger.warning("No specs were fetched — nothing to generate.")
        return []

    generated = []
    for spec_path in saved_specs:
        spec_path = Path(spec_path)
        client_name = spec_path.stem
        service_file = service_dir / f"{client_name}.py"
        logger.info(f"Generating client for {client_name}")
        generate_client(spec_path, service_file)
        generated.append(service_file)

    logger.info(f"✓ Generated {len(generated)} clients in {service_dir}")
    return generated


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Fetch and generate OpenAPI clients.")
    parser.add_argument("--env", default=None, help="Environment from config.yaml")
    parser.add_argument("--spec-dir", default="specs", help="Output dir for specs")
    parser.add_argument(
        "--service-dir", default="service", help="Output dir for clients"
    )
    parser.add_argument(
        "--service", default=None, help="Optional service name to fetch/generate only"
    )
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")

    args = parser.parse_args()
    logging.basicConfig(
        level=logging.DEBUG if args.debug else logging.INFO,
        format="%(levelname)s: %(message)s",
    )

    run_fetch_and_generate(
        env=args.env,
        spec_dir=args.spec_dir,
        service_dir=args.service_dir,
        service_name=args.service,
    )
