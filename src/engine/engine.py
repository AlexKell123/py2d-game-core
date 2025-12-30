from src.engine.backend_factory import IBackendFactory
from src.engine.config.config import EngineConfig
from src.engine.engine_services import EngineServices
from src.engine.utils.logger import log


class Engine:
    """
    Engine facade.

    Engine является точкой входа для игрового кода и предоставляет
    доступ к backend-независимым сервисам:
    - display
    - renderer
    - resources
    - timing
    - collisions
    - system

    Конкретный backend определяется через IBackendFactory.
    """

    def __init__(self, backend_factory: IBackendFactory, config: EngineConfig):
        backend_factory_cls = type(backend_factory).__name__
        log(f"Initializing Engine with backend factory: {backend_factory_cls} ...")

        services: EngineServices = backend_factory.build_engine(config)

        self.display = services.display
        self.renderer = services.renderer
        self.resources = services.resources
        self.timing = services.timing
        self.collisions = services.collisions
        self.system = services.system

        log(f"Initializing Engine with backend factory: {backend_factory_cls} OK")
