import logging
import re
import os
import json
import copy
from urllib.parse import urljoin, urlparse
import httpx
from bs4 import BeautifulSoup

try:
    import yaml
except ImportError:
    yaml = None

# -------------------------
# Logging setup
# -------------------------
logger = logging.getLogger("fetch")
handler = logging.StreamHandler()
formatter = logging.Formatter("[%(levelname)s] %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.INFO)
logger.propagate = False


# -------------------------
# HTTP helpers
# -------------------------
def fetch_page(url):
    """Fetching all"""
    logger.debug(f"Fetching: {url}")
    r = httpx.get(url, timeout=15)
    r.raise_for_status()
    return r.text


def derive_initializer_url(swagger_ui_url):
    """split"""
    if swagger_ui_url.endswith("index.html"):
        initializer_url = swagger_ui_url.rsplit("/", 1)[0] + "/swagger-initializer.js"
    else:
        initializer_url = swagger_ui_url
    logger.debug(f"Derived initializer URL: {initializer_url}")
    return initializer_url


def extract_config_url(js_text):
    """Extract configUrl from swagger-initializer.js"""
    config_match = re.search(r'"configUrl"\s*:\s*["\']([^"\']+)["\']', js_text)
    if config_match:
        logger.debug("Found configUrl in initializer.js")
        return [config_match.group(1)]
    return []


def name_from_url(url):
    """Generate a Python-safe client name based on the service path"""
    path = urlparse(url).path
    segments = [p for p in path.split("/") if p]
    for seg in segments:
        if "-service" in seg or "-component" in seg:
            return re.sub(r"[^a-zA-Z0-9_]", "_", seg.lower())
    if segments:
        return re.sub(r"[^a-zA-Z0-9_]", "_", segments[-1].lower())
    return "unknown"


# -------------------------
# OpenAPI merging helpers
# -------------------------
def merge_openapi_specs(specs):
    """Merge multiple OpenAPI spec dicts into one"""
    if not specs:
        return {}

    merged = copy.deepcopy(specs[0])
    for spec in specs[1:]:
        # Merge paths
        merged.setdefault("paths", {}).update(spec.get("paths", {}))

        # Merge components
        if "components" in spec:
            merged.setdefault("components", {})
            for key, val in spec["components"].items():
                merged["components"].setdefault(key, {}).update(val)

    return merged


def download_and_merge_specs(urls, target_dir, client_name):
    """
    Download multiple spec URLs and merge them into a single spec file.
    """
    specs = []
    ext = None

    for url in urls:
        logger.info(f"→ Downloading spec from {url}")
        try:
            r = httpx.get(url, timeout=20)
            r.raise_for_status()
        except Exception as e:
            logger.error(f"Failed to download spec {url}: {e}")
            continue

        content_type = r.headers.get("Content-Type", "").lower()
        if ext is None:
            ext = (
                ".yaml" if "yaml" in content_type or "yml" in content_type else ".json"
            )

        try:
            if ext == ".json":
                specs.append(r.json())
            else:
                if yaml is None:
                    logger.error("PyYAML is required to parse YAML specs")
                    return None
                specs.append(yaml.safe_load(r.text))
        except Exception as e:
            logger.error(f"Failed to parse spec {url}: {e}")

    if not specs:
        return None

    merged_spec = merge_openapi_specs(specs)
    file_path = os.path.join(target_dir, f"{client_name}{ext}")

    try:
        if ext == ".json":
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(merged_spec, f, indent=2)
        else:
            with open(file_path, "w", encoding="utf-8") as f:
                yaml.safe_dump(merged_spec, f)
    except Exception as e:
        logger.error(f"Failed to save merged spec: {e}")
        return None

    logger.info(f"✓ Saved merged spec: {file_path}")
    return file_path


# -------------------------
# Extract /api-docs URLs
# -------------------------
def extract_spec_urls(swagger_ui_url):
    """extract urls"""
    initializer_url = derive_initializer_url(swagger_ui_url)
    logger.info(f"Processing Swagger-UI: {swagger_ui_url}")

    specs = []
    try:
        js_text = fetch_page(initializer_url)
        config_urls = extract_config_url(js_text)

        if not config_urls:
            logger.warning(f"No config URLs found in {initializer_url}")
            return specs

        for cfg in config_urls:
            full_cfg_url = urljoin(initializer_url, cfg)
            logger.info(f"Following configUrl → {full_cfg_url}")

            try:
                cfg_text = fetch_page(full_cfg_url)
            except Exception as e:
                logger.warning(f"Failed to fetch config {full_cfg_url}: {e}")
                continue

            # Try JSON first
            found_urls = []
            try:
                cfg_json = json.loads(cfg_text)
                if "urls" in cfg_json:
                    found_urls = [u["url"] for u in cfg_json["urls"] if "url" in u]
                elif "url" in cfg_json:
                    found_urls = [cfg_json["url"]]
            except Exception:
                # Fallback: YAML or other
                found_urls = re.findall(r'url\s*:\s*"?(.*api-docs[^"\s]*)"?', cfg_text)

            if not found_urls and "api-docs" in full_cfg_url:
                found_urls = [full_cfg_url]

            for spec_url in found_urls:
                full_spec_url = urljoin(full_cfg_url, spec_url)
                specs.append(full_spec_url)
                logger.debug(f"Found API spec: {full_spec_url}")

    except Exception as e:
        logger.error(f"Failed to process initializer {initializer_url}: {e}")

    return specs


# -------------------------
# Listing page helpers
# -------------------------
def extract_swagger_ui_links(listing_page_url):
    """extractor"""
    logger.info(f"Fetching listing page: {listing_page_url}")
    html = fetch_page(listing_page_url)
    soup = BeautifulSoup(html, "html.parser")
    links = []

    for a in soup.find_all("a", href=True):
        href = a["href"]
        if "/swagger-ui/" in href:
            full_url = urljoin(listing_page_url, href)
            links.append(full_url)

    logger.info(f"Found {len(links)} Swagger-UI links on listing page")
    return links


def fetch_specs_from_listing(
    listing_page_url, out_dir="specs", service_name: str | None = None
):
    """fetching specs"""
    os.makedirs(out_dir, exist_ok=True)
    swagger_ui_links = extract_swagger_ui_links(listing_page_url)
    logger.info(f"the links are: {swagger_ui_links}")
    if service_name:
        filtered_links = []
        for link in swagger_ui_links:
            path = urlparse(link).path
            segments = [p for p in path.split("/") if p]
            # Check if any segment matches the requested hyphenated service name
            if any(service_name.lower() in seg.lower() for seg in segments):
                filtered_links.append(link)
        swagger_ui_links = filtered_links

    if not swagger_ui_links:
        logger.warning("No matching Swagger-UI links found on the listing page.")
        return []

    spec_urls_by_client = {}
    for ui_url in swagger_ui_links:
        try:
            spec_urls = extract_spec_urls(ui_url)
            if not spec_urls:
                continue
            for spec_url in spec_urls:
                client_name = name_from_url(spec_url)
                urls = spec_urls_by_client.setdefault(client_name, [])
                if spec_url not in urls:
                    urls.append(spec_url)
        except Exception as e:
            logger.error(f"Failed to fetch specs from {ui_url}: {e}")
    saved_paths = []
    for client_name, spec_urls in spec_urls_by_client.items():
        path = download_and_merge_specs(spec_urls, out_dir, client_name)
        if path:
            saved_paths.append(path)
    logger.info(f"Finished fetching. Saved {len(saved_paths)} merged specs.")
    return saved_paths


# -------------------------
# CLI
# -------------------------
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Fetch OpenAPI specs from Swagger listings."
    )
    parser.add_argument(
        "url", help="URL of the listing page containing Swagger-UI links"
    )
    parser.add_argument(
        "--out", default="specs", help="Output directory for downloaded specs"
    )
    parser.add_argument("--service", default=None, help="Service filter")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")

    args = parser.parse_args()
    if args.debug:
        logger.setLevel(logging.DEBUG)

    fetch_specs_from_listing(args.url, args.out, args.service)
