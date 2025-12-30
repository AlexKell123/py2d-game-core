import pygame

from src.engine.interfaces.system import ISystem
from src.engine.utils.logger import log


class PygameSystem(ISystem):
    """
    Pygame implementation of ISystem.

    Связывает display и timing и выполняет:
    - обработку системных событий pygame
    - вывод canvas на экран
    - обновление тайминга кадра

    Прямой доступ к внутренним методам display и timing
    является преднамеренным и изолирован в рамках бэкэнд-слоя.
    """

    def __init__(self, display, timing):
        """
        Parameters
        ----------
        display : PygameDisplay
            Backend-specific объект отображения.
        timing : PygameTiming
            Backend-specific объект тайминга.
        """
        self._display = display
        self._timing = timing
        self._is_running = True

    def begin_frame(self) -> None:
        """
        Начало кадра.

        Метод должен вызываться один раз за кадр.

        Обрабатывает системные события pygame и
        обновляет состояние backend-а.
        """
        self._check_events()

    def end_frame(self) -> None:
        """
        Конец кадра.

        Метод должен вызываться один раз за кадр.

        Выполняет:
        - вывод canvas на экран
        - обновление тайминга и delta-time
        """
        self._display._present()  # noqa / noinspection PyProtectedMember
        self._timing._tick()  # noqa / noinspection PyProtectedMember

    @property
    def is_running(self) -> bool:
        """
        Флаг состояния системного цикла.

        Returns
        -------
        bool
            True — backend продолжает работу.
            False — backend запросил завершение.
        """
        return self._is_running

    def _check_events(self) -> None:
        """
        Обработать системные события pygame.

        Метод читает очередь событий pygame и реагирует
        только на события, влияющие на жизненный цикл backend-а:
        - QUIT
        - VIDEORESIZE

        Игровая логика и пользовательский ввод
        намеренно не обрабатываются здесь.
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                log("QUIT event received")
                self._is_running = False

            elif event.type == pygame.VIDEORESIZE:
                log("VIDEORESIZE event received")
                self._display._handle_resize((event.w, event.h))    # noqa / noinspection PyProtectedMember

    def quit(self) -> None:
        """
        Корректно завершить работу pygame backend.

        Закрывает окно и освобождает все ресурсы pygame.

        Метод должен вызываться после завершения
        основного игрового цикла.
        """
        log("Pygame backend quit.")
        pygame.quit()
