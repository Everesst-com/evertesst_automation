import os
from pathlib import Path
import yaml
from dotenv import load_dotenv

load_dotenv()  # load .env first


def _substitute_env_vars(obj, env):
    """Recursively substitute environment variables and the selected environment."""
    if isinstance(obj, str):
        if obj.startswith("${") and obj.endswith("}"):
            obj = os.getenv(obj[2:-1], "")
        return obj.replace("{{env}}", env)
    if isinstance(obj, dict):
        return {k: _substitute_env_vars(v, env) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_substitute_env_vars(i, env) for i in obj]
    return obj


def _merge_config(common, environment):
    """Merge environment-specific settings over shared settings recursively."""
    merged = dict(common)
    for key, value in environment.items():
        if isinstance(merged.get(key), dict) and isinstance(value, dict):
            merged[key] = _merge_config(merged[key], value)
        else:
            merged[key] = value
    return merged


class ConfigLoader:
    def __init__(self, config_path=None):
        if config_path is None:
            config_path = Path(__file__).parent.parent.parent / "config" / "config.yaml"
        self.config_path = Path(config_path).resolve()
        with open(self.config_path) as f:
            raw = yaml.safe_load(f)
        self.default_env = raw.get("default")
        self.common = raw.get("common", {})
        self.environments = raw.get("environments", {})

    def load(self, env=None):
        """loads the settings"""
        env = (env or self.default_env).lower()
        environment = self.environments.get(env)
        conf = _merge_config(self.common, environment) if environment is not None else {}
        conf = _substitute_env_vars(conf, env)
        conf["env_name"] = env
        return conf


# Convenience singleton
config_loader = ConfigLoader()
