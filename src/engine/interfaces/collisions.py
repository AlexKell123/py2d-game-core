from abc import ABC, abstractmethod
from typing import Any, Tuple


class ICollisions(ABC):
    """
    Backend-independent collision interface.

    Collisions отвечает за создание данных для столкновений
    (collision data) и проверку пересечений между объектами.

    Все создаваемые и принимаемые объекты являются backend-specific
    и должны рассматриваться игровым кодом как opaque-объекты
    (например pygame.Mask, Godot CollisionShape2D, Box2D Fixture и т.п.).
    """

    @abstractmethod
    def create_collision_data(self, source: Any) -> Any:
        """
        Создать backend-specific данные для столкновений.

        Parameters
        ----------
        source : Any
            Backend-specific Image object, ранее созданный
            с помощью IResources.load_image().

        Returns
        -------
        Any
            Backend-specific collision data, хранится и переиспользуется
            игровым кодом, но не анализируется напрямую.
        """

    @abstractmethod
    def check_overlap(
            self,
            collision_data1: Any,
            position1: Tuple[float, float],
            collision_data2: Any,
            position2: Tuple[float, float],
    ) -> bool:
        """
        Проверить пересечение двух объектов.

        Parameters
        ----------
        collision_data1 : Any
            Backend-specific collision data первого объекта.
        position1 : Tuple[float, float]
            Позиция первого объекта (x, y).
        collision_data2 : Any
            Backend-specific collision data второго объекта.
        position2 : Tuple[float, float]
            Позиция второго объекта (x, y).

        Returns
        -------
        bool
            True — если объекты пересекаются,
            False — если пересечения нет.
        """
