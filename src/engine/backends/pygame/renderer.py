import pygame

from src.engine.interfaces.renderer import IRenderer
from src.engine.backends.pygame.display import PygameDisplay



class PygameRenderer(IRenderer):
    """
    Pygame implementation of IRenderer.

    Работает с backend-specific объектами pygame:
    - изображения: pygame.Surface
    - canvas: pygame.Surface

    Renderer не управляет окном и выводом кадра —
    эти задачи выполняет модуль Display.
    """

    def __init__(self, display: PygameDisplay):
        """
        Создать pygame-renderer.

        Parameters
        ----------
        display : PygameDisplay
            Реализация IDisplay для pygame-бэкэнда.

        Notes
        -----
        Renderer напрямую использует внутренний canvas Display.
        Canvas является деталью реализации pygame-бэкэнда
        и не входит в публичный контракт Display.
        """
        self._canvas = display._canvas   # noqa / noinspection PyProtectedMember

    def draw(self, image, position):
        """
        Нарисовать изображение на canvas.

        Parameters
        ----------
        image : pygame.Surface
            Изображение для отрисовки.
        position : Tuple[int, int]
            Позиция (x, y) верхнего левого угла изображения.
        """
        self._canvas.blit(image, position)

    def scale_image(self, image, size):
        """
        Создать масштабированную копию изображения.

        Parameters
        ----------
        image : pygame.Surface
            Исходное изображение.
        size : Tuple[int, int]
            Новый размер (width, height).

        Returns
        -------
        pygame.Surface
            Новое изображение с применённым масштабированием.
        """
        return pygame.transform.scale(image, size)

    def flip_image(self, image):
        """
        Создать горизонтально отражённую копию изображения.

        Parameters
        ----------
        image : pygame.Surface
            Исходное изображение.

        Returns
        -------
        pygame.Surface
            Новое изображение после отражения.
        """
        return pygame.transform.flip(image, True, False)

    def rotate_image(self, image, deg):
        """
        Создать повернутую копию изображения.

        Parameters
        ----------
        image : pygame.Surface
            Исходное изображение.
        deg : float
            Угол поворота в градусах (против часовой стрелки).

        Returns
        -------
        pygame.Surface
            Новое изображение после поворота.
        """
        return pygame.transform.rotate(image, deg)

    def draw_rect(self, x, y, width, height, color, line_width=1):
        """
        Нарисовать прямоугольник на canvas.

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
            Цвет в формате, поддерживаемом pygame.
            (RGB(A) tuple или строка, например '#ffffff')
        line_width : int, optional
            Толщина линии. Если 0 — прямоугольник заполняется.
        """
        pygame.draw.rect(self._canvas, color, (x, y, width, height), line_width)
