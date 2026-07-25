import pygame
import sys

from settings import *


# ======================================
# MENU CLASS
# ======================================

class Menu:

    def __init__(self):

        # ======================================
        # FONT
        # ======================================

        self.title_font = pygame.font.SysFont(
            "Arial",
            80,
            bold=True
        )

        self.menu_font = pygame.font.SysFont(
            "Arial",
            36,
            bold=True
        )

        self.small_font = pygame.font.SysFont(
            "Arial",
            22
        )

        # ======================================
        # MENU PAGE
        # ======================================

        # main
        # setting

        self.page = "main"

        # ======================================
        # DISPLAY SETTING
        # ======================================

        self.fullscreen = False

        self.resolutions = [

            (1200, 800),
            (1366, 768),
            (1600, 900),
            (1920, 1080)

        ]

        self.selected_resolution = 0

        # ======================================
        # MAIN MENU BUTTON
        # ======================================

        self.start_button = pygame.Rect(

            WIDTH // 2 - 140,
            300,
            280,
            60

        )

        self.setting_button = pygame.Rect(

            WIDTH // 2 - 140,
            390,
            280,
            60

        )

        self.exit_button = pygame.Rect(

            WIDTH // 2 - 140,
            480,
            280,
            60

        )

        # ======================================
        # DISPLAY MODE BUTTON
        # ======================================

        self.window_button = pygame.Rect(

            WIDTH // 2 - 170,
            210,
            340,
            55

        )

        self.fullscreen_button = pygame.Rect(

            WIDTH // 2 - 170,
            280,
            340,
            55

        )

        # ======================================
        # RESOLUTION BUTTON
        # ======================================

        self.resolution_buttons = []

        start_y = 390

        for i in range(len(self.resolutions)):

            button = pygame.Rect(

                WIDTH // 2 - 170,

                start_y + (i * 60),

                340,

                50

            )

            self.resolution_buttons.append(button)

        # ======================================
        # BACK BUTTON
        # ======================================

        self.back_button = pygame.Rect(

            WIDTH // 2 - 140,

            HEIGHT - 90,

            280,

            55

        )
            # ======================================
    # DRAW BUTTON
    # ======================================

    def draw_button(
        self,
        screen,
        rect,
        text,
        color
    ):

        mouse = pygame.mouse.get_pos()

        hover = rect.collidepoint(mouse)

        draw_color = color

        # Hover Effect
        if hover:

            draw_color = (

                min(color[0] + 30, 255),

                min(color[1] + 30, 255),

                min(color[2] + 30, 255)

            )

        # Button
        pygame.draw.rect(

            screen,

            draw_color,

            rect,

            border_radius=10

        )

        pygame.draw.rect(

            screen,

            WHITE,

            rect,

            2,

            border_radius=10

        )

        # Text
        label = self.menu_font.render(

            text,

            True,

            WHITE

        )

        screen.blit(

            label,

            (

                rect.centerx - label.get_width() // 2,

                rect.centery - label.get_height() // 2

            )

        )


    # ======================================
    # UPDATE MENU
    # ======================================

    def update(self, events):

        for event in events:

            # ==================================
            # MOUSE CLICK
            # ==================================

            if event.type == pygame.MOUSEBUTTONDOWN:

                mouse = pygame.mouse.get_pos()

                # ===============================
                # MAIN PAGE
                # ===============================

                if self.page == "main":

                    # START
                    if self.start_button.collidepoint(mouse):

                        return "game"

                    # SETTING
                    elif self.setting_button.collidepoint(mouse):

                        self.page = "setting"

                    # EXIT
                    elif self.exit_button.collidepoint(mouse):

                        pygame.quit()

                        sys.exit()

                # ===============================
                # SETTING PAGE
                # ===============================

                elif self.page == "setting":

                    # Window Mode
                    if self.window_button.collidepoint(mouse):

                        self.fullscreen = False

                        return "windowed"

                    # Fullscreen
                    elif self.fullscreen_button.collidepoint(mouse):

                        self.fullscreen = True

                        return "fullscreen"

                    # Resolution
                    for i, button in enumerate(self.resolution_buttons):

                        if button.collidepoint(mouse):

                            self.selected_resolution = i

                            return f"resolution_{i}"

                    # Back
                    if self.back_button.collidepoint(mouse):

                        self.page = "main"

            # ==================================
            # KEYBOARD
            # ==================================

            if event.type == pygame.KEYDOWN:

                # ESC kembali ke menu utama
                if event.key == pygame.K_ESCAPE:

                    if self.page == "setting":

                        self.page = "main"

        return "menu"
        # ======================================
    # DRAW MENU
    # ======================================

    def draw(self, screen):

        # ======================================
        # BACKGROUND
        # ======================================

        screen.fill((25, 25, 35))

        # Bulan
        pygame.draw.circle(
            screen,
            MOON,
            (1050, 100),
            45
        )

        # Bintang
        stars = [

            (120, 60),
            (220, 140),
            (360, 80),
            (520, 120),
            (700, 60),
            (850, 140),
            (980, 90),
            (1120, 170)

        ]

        for star in stars:

            pygame.draw.circle(

                screen,

                WHITE,

                star,

                2

            )

        # ======================================
        # MAIN MENU
        # ======================================

        if self.page == "main":

            # Title
            title = self.title_font.render(

                "ErNess",

                True,

                WHITE

            )

            screen.blit(

                title,

                (

                    WIDTH // 2 - title.get_width() // 2,

                    120

                )

            )

            # Subtitle
            subtitle = self.small_font.render(

                "2D Platformer Game By Muhammad Rizki Al Syahputra",

                True,

                GRAY

            )

            screen.blit(

                subtitle,

                (

                    WIDTH // 2 - subtitle.get_width() // 2,

                    210

                )

            )

            # Start
            self.draw_button(

                screen,

                self.start_button,

                "START",

                (40, 170, 40)

            )

            # Setting
            self.draw_button(

                screen,

                self.setting_button,

                "SETTINGS",

                (60, 120, 220)

            )

            # Exit
            self.draw_button(

                screen,

                self.exit_button,

                "EXIT",

                (190, 60, 60)

            )

            # Version
            version = self.small_font.render(

                "Version 0.2",

                True,

                GRAY

            )

            screen.blit(

                version,

                (20, HEIGHT - 35)

            )

        # ======================================
        # SETTING PAGE
        # ======================================

        elif self.page == "setting":

                 # ======================================
            # TITLE
            # ======================================

            title = self.title_font.render(
                "SETTINGS",
                True,
                WHITE
            )

            screen.blit(
                title,
                (
                    WIDTH // 2 - title.get_width() // 2,
                    60
                )
            )

            # ======================================
            # DISPLAY MODE
            # ======================================

            display = self.menu_font.render(
                "Display Mode",
                True,
                WHITE
            )

            screen.blit(
                display,
                (
                    WIDTH // 2 - display.get_width() // 2,
                    155
                )
            )

            # Windowed Button
            window_color = (80, 80, 80)

            if not self.fullscreen:
                window_color = (40, 180, 40)

            self.draw_button(
                screen,
                self.window_button,
                "WINDOWED",
                window_color
            )

            # Fullscreen Button
            fullscreen_color = (80, 80, 80)

            if self.fullscreen:
                fullscreen_color = (40, 180, 40)

            self.draw_button(
                screen,
                self.fullscreen_button,
                "FULLSCREEN",
                fullscreen_color
            )

            # ======================================
            # RESOLUTION
            # ======================================

            resolution = self.menu_font.render(
                "Resolution",
                True,
                WHITE
            )

            screen.blit(
                resolution,
                (
                    WIDTH // 2 - resolution.get_width() // 2,
                    355
                )
            )

            for i, button in enumerate(self.resolution_buttons):

                color = (80, 80, 80)

                if i == self.selected_resolution:
                    color = (40, 180, 40)

                text = (
                    f"{self.resolutions[i][0]} x "
                    f"{self.resolutions[i][1]}"
                )

                self.draw_button(
                    screen,
                    button,
                    text,
                    color
                )

            # ======================================
            # BACK BUTTON
            # ======================================

            self.draw_button(
                screen,
                self.back_button,
                "BACK",
                (180, 60, 60)
            )

            # ======================================
            # INFO
            # ======================================

            info = self.small_font.render(
                "Select display mode and resolution",
                True,
                GRAY
            )

            screen.blit(
                info,
                (
                    WIDTH // 2 - info.get_width() // 2,
                    HEIGHT - 130
                )
            )