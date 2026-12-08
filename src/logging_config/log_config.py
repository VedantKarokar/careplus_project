import json
import logging.config


def setup_logging(name: str | None = None):
    config_path = r"config/logging.json"
    with open(config_path) as f:
        config_file = json.load(f)
    logging.config.dictConfig(config_file)
    custom_logger = logging.getLogger(name)
    return custom_logger
