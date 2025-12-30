import pygame

from src.engine.backend_factory import IBackendFactory
from src.engine.config.config import EngineConfig
from src.engine.engine_services import EngineServices
from src.engine.backends.pygame.display import PygameDisplay
from src.engine.backends.pygame.renderer import PygameRenderer
from src.engine.backends.pygame.resources import PygameResources
from src.engine.backends.pygame.timing import PygameTiming
from src.engine.backends.pygame.collisions import PygameCollisions
from src.engine.backends.pygame.system import PygameSystem
from src.engine.utils.logger import log


class PygameBackendFactory(IBackendFactory):
    """
    Backend factory for pygame.

    Создаёт и связывает pygame-реализации engine-сервисов
    (display, renderer, resources, timing, collisions, system).
    """

    def build_engine(self, config: EngineConfig) -> EngineServices:
        log("Initializing pygame backend ...")
        pygame.init()

        display = PygameDisplay(config)
        renderer = PygameRenderer(display)
        resources = PygameResources()
        timing = PygameTiming(config)
        collisions = PygameCollisions()
        system = PygameSystem(display, timing)
        log("Initializing pygame backend OK")

        return EngineServices(
            display=display,
            renderer=renderer,
            resources=resources,
            timing=timing,
            collisions=collisions,
            system=system
        )
