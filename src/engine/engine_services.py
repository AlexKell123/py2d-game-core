from src.engine.interfaces.display import IDisplay
from src.engine.interfaces.renderer import IRenderer
from src.engine.interfaces.resources import IResources
from src.engine.interfaces.timing import ITiming
from src.engine.interfaces.collisions import ICollisions
from src.engine.interfaces.system import ISystem


class EngineServices:
    """
    Container for engine subsystems.

    Используется backend-фабриками для передачи
    сконфигурированных сервисов в Engine.
    """

    def __init__(
        self,
        display: IDisplay,
        renderer: IRenderer,
        resources: IResources,
        timing: ITiming,
        collisions: ICollisions,
        system: ISystem,
    ):

        self.display = display
        self.renderer = renderer
        self.resources = resources
        self.timing = timing
        self.collisions = collisions
        self.system = system
