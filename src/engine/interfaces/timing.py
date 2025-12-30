from abc import ABC, abstractmethod


class ITiming(ABC):
    """
    Backend-independent timing interface.

    Timing отвечает за предоставление информации о времени:
    - общего времени работы engine
    - delta-time между кадрами

    Timing является read-only интерфейсом для игрового кода.
    Управление частотой кадров и обновление delta-time
    выполняется системным циклом (ISystem), а не игровым кодом.
    """

    @abstractmethod
    def now(self) -> float:
        """
        Текущее время с момента запуска engine.

        Returns
        -------
        float
            Время в секундах с момента старта engine.
        """

    @abstractmethod
    def delta(self) -> float:
        """
        Длительность последнего кадра.

        Returns
        -------
        float
            Delta-time в секундах между текущим и предыдущим кадром.
        """
