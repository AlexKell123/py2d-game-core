import pygame

from src.engine.interfaces.collisions import ICollisions


class PygameCollisions(ICollisions):
    """
    Pygame implementation of ICollision.

    Использует pixel-perfect коллизии на основе pygame.Mask.
    """

    def create_collision_data(self, img):
        """
        Создать collision data из изображения.

        Parameters
        ----------
        img : pygame.Surface
            Изображение, из которого будет построена mask.

        Returns
        -------
        pygame.Mask
            Pixel-perfect маска для проверки коллизий.
        """
        return pygame.mask.from_surface(img)

    def check_overlap(self, collision_data1, position1, collision_data2, position2):
        """
        Проверить пересечение двух collision data.

        Позиции задаются как координаты верхнего левого угла
        соответствующих объектов в мировом пространстве.

        Parameters
        ----------
        collision_data1 : pygame.Mask
        position1 : Tuple[float, float]
        collision_data2 : pygame.Mask
        position2 : Tuple[float, float]

        Returns
        -------
        bool
            True, если объекты пересекаются, иначе False.
        """
        offset = (int(position2[0] - position1[0]), int(position2[1] - position1[1]))
        return collision_data1.overlap_area(collision_data2, offset) > 0
