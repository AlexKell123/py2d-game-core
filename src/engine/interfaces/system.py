from abc import ABC, abstractmethod


class ISystem(ABC):
    """
    Backend-independent system cycle interface.

    System управляет жизненным циклом кадра engine и отвечает за:
    - обработку системных событий - begin_frame
    - финализацию кадра (present, timing) - end_frame
    - завершение работы backend-а

    Игровая логика не должна напрямую управлять backend-таймингом
    или отображением.
    """

    @abstractmethod
    def begin_frame(self) -> None:
        """
        Начало кадра.

        Отвечает за:
        - обработку системных событий backend-а
        - обновление внутреннего состояния engine
          (например, is_running)
        """

    @abstractmethod
    def end_frame(self) -> None:
        """
        Конец кадра.

        Отвечает за:
        - вывод отрисованного кадра на экран (present)
        - обновление тайминга и delta-time
        """

    @property
    @abstractmethod
    def is_running(self) -> bool:
        """
        Состояние системного цикла.

        Returns
        -------
        bool
            True — backend продолжает работу.
            False — backend запросил завершение
            (например, окно было закрыто).
        """

    @abstractmethod
    def quit(self) -> None:
        """
        Корректно завершить backend.

        Закрыть окно, освободить ресурсы и
        корректно завершить backend-специфичные процессы.

        Метод должен вызываться после завершения
        основного игрового цикла.
        """
