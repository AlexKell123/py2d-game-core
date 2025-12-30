from abc import ABC, abstractmethod

from src.engine.config.config import EngineConfig
from src.engine.engine_services import EngineServices


class IBackendFactory(ABC):
    """
    Backend factory interface.

    Отвечает за создание и связывание backend-специфичных
    реализаций engine-сервисов.
    """

    @abstractmethod
    def build_engine(self, config: EngineConfig) -> EngineServices:
        """
        Создать и сконфигурировать сервисы для конкретного backend-а.
        """
