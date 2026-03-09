import os
from pathlib import Path
import yaml
from dotenv import load_dotenv

load_dotenv()  # load .env first


def _substitute_env_vars(obj):
    """Recursively substitute ${VAR} with environment variables."""
    if isinstance(obj, str) and obj.startswith("${") and obj.endswith("}"):
        return os.getenv(obj[2:-1], "")
    if isinstance(obj, dict):
        return {k: _substitute_env_vars(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_substitute_env_vars(i) for i in obj]
    return obj


class ConfigLoader:
    def __init__(self, config_path=None):
        if config_path is None:
            # Resolve the config path relative to the project root
            config_path = Path(__file__).parent.parent.parent / "config" / "config.yaml"
        self.config_path = Path(config_path).resolve()
        with open(self.config_path) as f:
            raw = yaml.safe_load(f)
        self.default_env = raw.get("default")
        self.environments = raw.get("environments", {})

    def load(self, env=None):
        env = env or self.default_env
        conf = self.environments.get(env, {})
        conf = _substitute_env_vars(conf)
        conf["env_name"] = env.lower()
        return conf


# Convenience singleton
config_loader = ConfigLoader()
