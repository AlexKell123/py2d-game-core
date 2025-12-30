from abc import ABC, abstractmethod
from typing import Tuple, Any


class IRenderer(ABC):
    """
    Backend-independent rendering interface.

    Renderer отвечает за отрисовку визуальных объектов и создание
    визуальных трансформаций изображений (масштабирование, поворот и т.д.).

    Все возвращаемые и принимаемые объекты являются backend-specific
    (например pygame.Surface, Godot Texture, OpenGL handle и т.п.).
    """

    @abstractmethod
    def draw(self, image: Any, position: Tuple[int, int]) -> None:
        """
        Нарисовать изображение в указанных координатах.

        Parameters
        ----------
        image : Any
            Backend-specific Image object, ранее созданный
            с помощью IResources.
        position : Tuple[int, int]
            Позиция (x, y) в координатах canvas / сцены.
        """

    @abstractmethod
    def scale_image(self, image: Any, size: Tuple[int, int]) -> Any:
        """
        Создать визуально масштабированную версию изображения.

        Parameters
        ----------
        image : Any
            Backend-specific Image object, ранее созданный
            с помощью IResources.
        size : Tuple[int, int]
            Новый размер (width, height).

        Returns
        -------
        Any
            Backend-specific Image object с применённым масштабированием.
        """

    @abstractmethod
    def flip_image(self, image: Any) -> Any:
        """
        Создать визуально отражённую по горизонтали версию изображения.

        Parameters
        ----------
        image : Any
            Backend-specific Image object, ранее созданный
            с помощью IResources.
        Returns
        -------
        Any
            Backend-specific Image object после отражения.
        """

    @abstractmethod
    def rotate_image(self, image: Any, deg: float) -> Any:
        """
        Создать визуально повернутую версию изображения.

        Parameters
        ----------
        image : Any
            Backend-specific Image object, ранее созданный
            с помощью IResources.
        deg : float
            Угол поворота в градусах (против часовой стрелки).

        Returns
        -------
        Any
            Backend-specific Image object после поворота.
        """

    @abstractmethod
    def draw_rect(
            self,
            x: int,
            y: int,
            width: int,
            height: int,
            color: Any,
            line_width: int = 1,
    ) -> None:
        """
        Нарисовать прямоугольник.

        Parameters
        ----------
        x : int
            Координата X верхнего левого угла.
        y : int
            Координата Y верхнего левого угла.
        width : int
            Ширина прямоугольника.
        height : int
            Высота прямоугольника.
        color : Any
            Backend-specific представление цвета.
        line_width : int, optional
            Толщина линии. Если 0 — прямоугольник заполняется.
        """
