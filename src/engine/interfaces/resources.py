from abc import ABC, abstractmethod
from typing import Any


class IResources(ABC):
    """
    Backend-independent resource loading interface.

    Отвечает за загрузку и создание графических ресурсов
    (изображений, шрифтов, текстовых изображений).

    Интерфейс НЕ определяет:
    - кэширование ресурсов
    - жизненный цикл объектов
    - формат хранения

    Все возвращаемые объекты являются backend-specific
    (pygame.Surface, Godot Texture, OpenGL handle и т.п.).
    """

    @abstractmethod
    def load_image(self, path: str, **options) -> Any:
        """
        Загрузить изображение.

        Parameters
        ----------
        path : str
            Путь или идентификатор ресурса (backend-specific).
        options :
            Backend-specific параметры
            (например: flags, format, filtering).

        Returns
        -------
        Any
            Backend-specific Image object, готовый к
            использованию в IRenderer и ICollisions.
            Тип и внутренняя структура зависят от активного backend.
        """

    @abstractmethod
    def load_font(self, path: str, **options) -> Any:
        """
        Загрузить или создать объект шрифта.

        Parameters
        ----------
        path : str
            Путь или идентификатор шрифта.
        options :
            Backend-specific параметры
            (например: size, style)

        Returns
        -------
        Any
            Backend-specific объект шрифта.
        """

    @abstractmethod
    def render_text(self, font: Any, text: str, **options) -> Any:
        """
        Создать изображение с отрендеренным текстом.

        Parameters
        ----------
        font : Any
            Backend-specific объект шрифта.
        text : str
            Текст для отображения.
        options :
            Backend-specific параметры
            (например: color, antialiasing)

        Returns
        -------
        Any
            Backend-specific объект изображения с текстом,
            который может быть отрисован через IRenderer.
        """
