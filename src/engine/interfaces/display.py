from abc import ABC, abstractmethod
from typing import Tuple


class IDisplay(ABC):
    """
    Backend-independent display and window management interface.

    Display отвечает за:
    - создание и конфигурацию окна / экрана
    - переключение режимов отображения (fullscreen, windowed, borderless)

    Интерфейс намеренно не описывает процесс рендеринга кадра.
    Финальный вывод изображения на экран, буферы, canvas,
    render targets или сцены являются деталями конкретного backend-а
    и не входят в контракт.
    """

    @abstractmethod
    def set_fullscreen(self) -> None:
        """
        Переключить отображение в полноэкранный режим.

        Конкретная реализация выбирает подходящий режим
        в соответствии с возможностями backend-а и платформы.
        """

    @abstractmethod
    def set_borderless(self) -> None:
        """
        Переключить отображение в оконный режим без рамок.

        Если backend не поддерживает borderless-режим,
        реализация может выбрать ближайшее возможное поведение.
        """

    @abstractmethod
    def set_window_mode(self, resolution: Tuple[int, int]) -> None:
        """
        Установить оконный режим с указанным разрешением.

        Parameters
        ----------
        resolution : Tuple[int, int]
            Размер окна (width, height) в пикселях.
        """
