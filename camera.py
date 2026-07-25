from settings import *


class Camera:

    def __init__(self):

        self.x = 0
        self.y = 0


    def update(self, player):

        # posisi player di tengah layar
        target_x = player.rect.centerx - WIDTH // 2

        # kamera bergerak halus
        self.x += (target_x - self.x) * CAMERA_SPEED

        # tidak boleh melewati kiri map
        if self.x < 0:
            self.x = 0


    def apply(self, rect):

        return rect.move(-self.x, 0)