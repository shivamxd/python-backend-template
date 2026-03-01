from configparser import ConfigParser
from pathlib import Path

configuration = ConfigParser()
config_path = Path(__file__).parent.parent.parent.parent / 'config.ini'
configuration.read(config_path)

def get_config_value(key: str) -> str:
    return configuration.get(configuration.default_section, key)

def get_config_value_or_default(key: str, default=None) -> str | None:
    return configuration.get(configuration.default_section, key, fallback=default)