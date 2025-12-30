from dataclasses import fields

import yaml

from .config import EngineConfig


def load_engine_config(path: str) -> EngineConfig:
    """
    Загрузить конфигурацию engine из YAML-файла.

    Неизвестные поля игнорируются.
    При отсутствии требуемых полей используются значения по умолчанию.
    При отсутствии файла используется конфигурация по умолчанию.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
    except FileNotFoundError:
        data = {}

    allowed = {field.name for field in fields(EngineConfig)}
    filtered_data = {key: value for key, value in data.items() if key in allowed}

    return EngineConfig(**filtered_data)
