import pygame

from src.engine.interfaces.timing import ITiming
from src.engine.utils.logger import log


class PygameTiming(ITiming):
    """
    Pygame implementation of ITiming.

    Использует pygame.time.Clock для:
    - ограничения FPS
    - вычисления delta-time

    Обновление времени кадра выполняется методом _tick(),
    который вызывается из системного цикла (ISystem).
    """

    def __init__(self, config):
        """
        Parameters
        ----------
        config :
            Backend-specific конфигурация отображения.
            Ожидается, что содержит:
            - FPS : int
        """
        self._fps = config.fps
        log(f'FPS: {self._fps}')
        self._clock = pygame.time.Clock()
        self._delta = 0.0

    def now(self):
        """
        Текущее время с момента запуска pygame.

        Returns
        -------
        float
            Время в секундах с момента старта pygame.
        """
        return pygame.time.get_ticks() / 1000.0

    def delta(self):
        """
        Длительность последнего кадра.

        Returns
        -------
        float
            Delta-time в секундах.
        """
        return self._delta

    def _tick(self):
        """
        Обновить тайминг текущего кадра.

        - Ограничивает FPS до заданного значения
        - Вычисляет delta-time

        Этот метод является backend-specific и не должен
        вызываться игровым кодом напрямую.
        """
        self._clock.tick(self._fps)
        self._delta = self._clock.get_time() / 1000.0
