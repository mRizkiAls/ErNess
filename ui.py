import pygame

from settings import *


# ======================================
# UI CLASS
# ======================================

class UI:

    def __init__(self):

        # ======================================
        # FONT
        # ======================================

        self.font_small = pygame.font.SysFont(
            "Arial",
            28
        )

        self.font_medium = pygame.font.SysFont(
            "Arial",
            36,
            bold=True
        )

        self.font_large = pygame.font.SysFont(
            "Arial",
            60,
            bold=True
        )

        # ======================================
        # GAME DATA
        # ======================================

        self.coin = 0
        self.level = 1
        self.health = 3
        self.timer = 0

    # ======================================
    # UPDATE
    # ======================================

    def update(self):

        self.timer += 1 / FPS

    # ======================================
    # DRAW
    # ======================================

    def draw(self, screen, clock):

        # ======================================
        # BACKGROUND PANEL
        # ======================================

        panel = pygame.Surface((260, 155))
        panel.set_alpha(0)
        panel.fill((0, 0, 0))

        screen.blit(panel, (10, 10))

        # ======================================
        # COIN
        # ======================================

        coin_text = self.font_small.render(
            f"Coin : {self.coin}",
            True,
            (255, 180, 0)
        )

        screen.blit(
            coin_text,
            (25, 20)
        )

        # ======================================
        # HEALTH
        # ======================================

        heart = "❤ " * self.health

        hp_text = self.font_small.render(
            heart,
            True,
            RED
        )

        screen.blit(
            hp_text,
            (25, 55)
        )

        # ======================================
        # LEVEL
        # ======================================

        level_text = self.font_small.render(
            f"Level : {self.level}",
            True,
            BLUE
        )

        screen.blit(
            level_text,
            (25, 90)
        )

        # ======================================
        # TIMER
        # ======================================

        timer_text = self.font_small.render(
            f"Time : {self.timer:.1f}s",
            True,
            BLACK
        )

        screen.blit(
            timer_text,
            (25, 125)
        )

        # ======================================
        # FPS
        # ======================================

        fps_text = self.font_small.render(
            f"FPS : {int(clock.get_fps())}",
            True,
            GREEN
        )

        screen.blit(
            fps_text,
            (
                WIDTH - 145,
                20
            )
        )