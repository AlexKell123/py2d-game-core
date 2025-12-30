from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class EngineConfig:
    """
    Engine configuration.

    Используется для конфигурации backend-а и систем engine.
    Может загружаться из файла или задаваться вручную.
    """

    caption: str = "Game"
    icon: str = "res/images/icons/app_icon.png"

    fullscreen: bool = True
    borderless: bool = False
    window_resolution: Tuple[int, int] = (640, 480)

    fps: int = 60

    virtual_resolution: Tuple[int, int] = (1920, 1080)
