import pygame

from src.engine.interfaces.display import IDisplay
from src.engine.utils.logger import log, log_error


class PygameDisplay(IDisplay):
    """
    Pygame implementation of IDisplay.

    Использует:
    - pygame.display для создания и управления окном
    - внутренний canvas (pygame.Surface) с виртуальным разрешением
    - масштабирование canvas под реальный размер окна

    Canvas, масштабирование и финальный вывод кадра являются
    внутренними деталями реализации pygame-бэкэнда и не входят
    в публичный контракт Display.
    """

    def __init__(self, config):
        """
        Создать и инициализировать pygame-окно.

        Parameters
        ----------
        config :
            Backend-specific конфигурация отображения.
            Ожидается, что содержит:
            - virtual_resolution : Tuple[int, int]
            - fullscreen : bool
            - borderless : bool
            - window_resolution : Tuple[int, int]
            - caption : str
            - icon : str
        """
        self._display = None

        self._virtual_resolution = config.virtual_resolution
        log(f"virtual_resolution: {self._virtual_resolution}")

        self._canvas = pygame.Surface(self._virtual_resolution, pygame.SRCALPHA)

        if config.fullscreen:
            self.set_fullscreen()
        elif config.borderless:
            self.set_borderless()
        else:
            self.set_window_mode(config.window_resolution)

        pygame.display.set_caption(config.caption)
        self._load_icon(config.icon)

    def _load_icon(self, icon_path):
        """
        Загрузить и установить иконку окна.

        Ошибки загрузки не прерывают работу приложения
        и логируются как некритичные.
        """
        try:
            icon = pygame.image.load(icon_path)
            pygame.display.set_icon(icon)
        except Exception as e:
            log_error(f'Icon loading error "{icon_path}": {str(e)}')

    def set_fullscreen(self):
        log("Switching display to fullscreen mode")
        self._display = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self._calc_scale()

    def set_borderless(self):
        log("Switching display to borderless mode")
        self._display = pygame.display.set_mode((0, 0), pygame.NOFRAME)
        self._calc_scale()

    def set_window_mode(self, resolution):
        log(f"Switching display to window mode: {resolution}")
        self._display = pygame.display.set_mode(resolution, pygame.RESIZABLE)
        self._calc_scale()

    def _calc_scale(self):
        """
        Пересчитать коэффициент масштабирования canvas
        и смещения для центрирования изображения в окне.
        """
        real_w, real_h = self._display.get_size()
        virtual_w, virtual_h = self._virtual_resolution

        k = min(real_w / virtual_w, real_h / virtual_h)

        self._scaled_w = int(virtual_w * k)
        self._scaled_h = int(virtual_h * k)

        self._offset_x = (real_w - self._scaled_w) // 2
        self._offset_y = (real_h - self._scaled_h) // 2

    def _present(self):
        """
        Выполнить финальный вывод кадра на экран.

        Масштабирует внутренний canvas под реальное окно,
        отображает его и очищает canvas для следующего кадра.

        Метод является внутренним для pygame-бэкэнда
        и вызывается системой управления циклом.
        """
        scaled = pygame.transform.smoothscale(self._canvas, (self._scaled_w, self._scaled_h))
        self._display.blit(scaled, (self._offset_x, self._offset_y))
        pygame.display.flip()
        self._canvas.fill((0, 0, 0, 0))

    def _handle_resize(self, resolution):
        """
        Обработать изменение размера окна.

        В текущей реализации resize обрабатывается
        пересозданием окна с новым разрешением и
        пересчётом параметров масштабирования canvas.

        Метод является внутренним для pygame-бэкэнда
        и не входит в публичный контракт Display.
        """
        self._calc_scale()
