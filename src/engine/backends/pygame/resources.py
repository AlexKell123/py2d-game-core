import pygame

from src.engine.interfaces.resources import IResources


class PygameResources(IResources):
    """
    Pygame implementation of IResources.

    Все возвращаемые объекты являются pygame-specific
    (pygame.Surface, pygame.font.Font).
    """

    def load_image(self, path, **options):
        """
        Загрузить изображение из файла и привести его
        к формату display с поддержкой alpha-канала.

        Parameters
        ----------
        path : str
            Путь к файлу изображения.
        options :
            В данной реализации не используются.

        Returns
        -------
        pygame.Surface
            Изображение, готовое к отрисовке через pygame.
        """
        return pygame.image.load(path).convert_alpha()

    def load_font(self, path, **options):
        """
        Загрузить шрифт pygame.

        Parameters
        ----------
        path : str
            Путь к файлу шрифта.
        options : dict
            Ожидаемые параметры:
            - size (int): размер шрифта (обязательный)

        Returns
        -------
        pygame.font.Font
            Объект шрифта pygame.

        Raises
        ------
        ValueError
            Если параметр 'size' не передан.
        """
        if "size" not in options:
            raise ValueError("Font size must be provided")
        return pygame.font.Font(path, options["size"])

    def render_text(self, font, text, **options):
        """
        Отрендерить текст в изображение pygame.

        Parameters
        ----------
        font : pygame.font.Font
            Объект шрифта pygame.
        text : str
            Текст для отображения.
        options : dict
            Ожидаемые параметры:
            - color (tuple | str): цвет текста (обязательный)
            (RGB(A) tuple или строка, например '#ffffff')

        Returns
        -------
        pygame.Surface
            Изображение с отрендеренным текстом.

        Raises
        ------
        ValueError
            Если параметр 'color' не передан.
        """
        if "color" not in options:
            raise ValueError("Font color must be provided")
        color = options["color"]
        if isinstance(color, str):
            color = pygame.Color(color)
        return font.render(text, True, color)
