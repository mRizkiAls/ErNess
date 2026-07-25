import pygame
from settings import *


# ======================================
# PLAYER CLASS
# ======================================

class Player:

    def __init__(self, x, y):

        # Player
        self.rect = pygame.Rect(
            x,
            y,
            PLAYER_WIDTH,
            PLAYER_HEIGHT
        )

        self.color = RED

        # Movement
        self.speed = PLAYER_SPEED
        self.gravity = GRAVITY
        self.jump_power = JUMP_POWER

        self.velocity_y = 0
        self.on_ground = False

        # Lives
        self.lives = 3

        # Spawn
        self.spawn_x = x
        self.spawn_y = y

        # Invincible
        self.invincible = 0


    # ======================================
    # RESPAWN
    # ======================================

    def respawn(self):

        self.rect.x = self.spawn_x
        self.rect.y = self.spawn_y

        self.velocity_y = 0
        self.on_ground = False


    # ======================================
    # DAMAGE
    # ======================================

    def take_damage(self):

        if self.invincible > 0:
            return

        self.lives -= 1

        self.invincible = 60

        self.respawn()


    # ======================================
    # UPDATE
    # ======================================

    def update(self, keys, world):

        # ==========================
        # HORIZONTAL
        # ==========================

        old_x = self.rect.x

        if keys[pygame.K_a]:
            self.rect.x -= self.speed

        if keys[pygame.K_d]:
            self.rect.x += self.speed

        for block in world.blocks:

            if self.rect.colliderect(block):

                # Menabrak dari kiri
                if self.rect.x > old_x:

                    self.rect.right = block.left

                # Menabrak dari kanan
                elif self.rect.x < old_x:

                    self.rect.left = block.right

        # ==========================
        # JUMP
        # ==========================

        if keys[pygame.K_SPACE] and self.on_ground:

            self.velocity_y = self.jump_power
            self.on_ground = False

        # ==========================
        # GRAVITY
        # ==========================

        self.velocity_y += self.gravity

        self.rect.y += self.velocity_y

        self.on_ground = False

        # ==========================
        # BLOCK COLLISION
        # ==========================

        for block in world.blocks:

            if self.rect.colliderect(block):

                # Dari atas
                if self.velocity_y > 0:

                    self.rect.bottom = block.top
                    self.velocity_y = 0
                    self.on_ground = True

                # Dari bawah
                elif self.velocity_y < 0:

                    self.rect.top = block.bottom
                    self.velocity_y = 0

        # ==========================
        # GROUND
        # ==========================

        if self.rect.colliderect(world.ground):

            self.rect.bottom = world.ground.top

            self.velocity_y = 0

            self.on_ground = True

        # ==========================
        # INVINCIBLE
        # ==========================

        if self.invincible > 0:

            self.invincible -= 1

        # ==========================
        # WORLD LIMIT
        # ==========================

        if self.rect.left < 0:

            self.rect.left = 0

        world_end = self.finish_limit if hasattr(self, "finish_limit") else WORLD_WIDTH

        if self.rect.right > world_end:

            self.rect.right = world_end


    # ======================================
    # DRAW
    # ======================================

    def draw(self, screen, camera):

        # Berkedip saat kebal
        if self.invincible > 0:

            if self.invincible % 8 < 4:
                return

        pygame.draw.rect(
            screen,
            self.color,
            camera.apply(self.rect)
        )