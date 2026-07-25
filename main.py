import pygame
import sys

from settings import *
from player import Player
from worlds.world import World
from worlds.world2 import World2
from worlds.world3 import World3
from camera import Camera
from ui import UI
from menu import Menu
from level import LevelManager

pygame.init()
pygame.mixer.init()


# ======================================
# GAME CLASS
# ======================================

class Game:

    def __init__(self):

        # ======================================
        # WINDOW
        # ======================================

        self.current_resolution = (WIDTH, HEIGHT)

        self.fullscreen = False

        self.screen = pygame.display.set_mode(
            self.current_resolution
        )

        pygame.display.set_caption(TITLE)

        # ======================================
        # CLOCK
        # ======================================

        self.clock = pygame.time.Clock()

        self.running = True

        # ======================================
        # GAME STATE
        # ======================================

        # menu
        # settings
        # game
        # game_over
        # win

        self.state = "menu"

        # ======================================
        # GAME OBJECT
        # ======================================
        self.level = 1
        self.level_manager = LevelManager()

        self.world = self.level_manager.world

        self.player = Player(
            120,
            HEIGHT - 300
        )

        self.camera = Camera()

        self.ui = UI()

        self.menu = Menu()

        # ======================================
        # MUSIC PATH
        # ======================================

        self.menu_music = "assets/music/menu.mp3"

        self.game_music = "assets/music/game.mp3"

        self.gameover_music = "assets/music/gameover.mp3"

        self.win_music = "assets/music/victory.mp3"

        # ======================================
        # FONT
        # ======================================

        self.title_font = pygame.font.SysFont(
            "Arial",
            72,
            bold=True
        )

        self.info_font = pygame.font.SysFont(
            "Arial",
            30
        )

            # ======================================
    # PLAY MUSIC
    # ======================================

    def play_music(self, music_file, loop=True):

        try:

            # Jika musik yang sama sedang diputar, tidak perlu reload
            current = pygame.mixer.music.get_busy()

            pygame.mixer.music.stop()

            pygame.mixer.music.load(music_file)

            pygame.mixer.music.set_volume(0.5)

            if loop:

                pygame.mixer.music.play(-1)

            else:

                pygame.mixer.music.play()

        except Exception as e:

            print("Music Error :", e)

    # ======================================
    # CHANGE DISPLAY
    # ======================================

    def change_display(self, action):

        # ----------------------------
        # WINDOWED
        # ----------------------------

        if action == "windowed":

            self.fullscreen = False

            self.screen = pygame.display.set_mode(
                self.current_resolution
            )

        # ----------------------------
        # FULLSCREEN
        # ----------------------------

        elif action == "fullscreen":

            self.fullscreen = True

            self.screen = pygame.display.set_mode(
                self.current_resolution,
                pygame.FULLSCREEN
            )

        # ----------------------------
        # CHANGE RESOLUTION
        # ----------------------------

        elif action.startswith("resolution_"):

            index = int(action.split("_")[1])

            self.current_resolution = (
                self.menu.resolutions[index]
            )

            if self.fullscreen:

                self.screen = pygame.display.set_mode(
                    self.current_resolution,
                    pygame.FULLSCREEN
                )

            else:

                self.screen = pygame.display.set_mode(
                    self.current_resolution
                )

    # ======================================
    # RESET GAME
    # ======================================

    def reset_game(self):

        self.world = World()

        self.player.respawn()

        self.player.lives = 3

        self.ui.health = 3

        self.ui.coin = 0

        self.ui.timer = 0

        self.camera.x = 0

    # ======================================
    # GO MENU
    # ======================================

    def back_to_menu(self):

        self.reset_game()

        self.play_music(self.menu_music)

        self.state = "menu"

        # ======================================
    # EVENT
    # ======================================

    def events(self):

        events = pygame.event.get()

        for event in events:

            # ==============================
            # CLOSE GAME
            # ==============================

            if event.type == pygame.QUIT:

                pygame.quit()
                sys.exit()

            # ==============================
            # KEYBOARD
            # ==============================

            if event.type == pygame.KEYDOWN:

                # ESC
                if event.key == pygame.K_ESCAPE:

                    # Dari game kembali ke menu
                    if self.state == "game":

                        self.back_to_menu()

                    # Dari game over kembali ke menu
                    elif self.state == "game_over":

                        self.back_to_menu()

                    # Dari menang kembali ke menu
                    elif self.state == "win":

                        self.back_to_menu()

        return events


    # ======================================
    # UPDATE GAME
    # ======================================

    def update(self):

        keys = pygame.key.get_pressed()

        # ==============================
        # UPDATE PLAYER
        # ==============================

        self.player.update(
            keys,
            self.world
        )

        # ==============================
        # COLLECT COINS
        # ==============================

        for coin in self.world.coins[:]:

            if self.player.rect.colliderect(coin):

                self.world.coins.remove(coin)

                self.ui.coin += 1

        # ==============================
        # UPDATE CAMERA
        # ==============================

        self.camera.update(
            self.player
        )

        # ==============================
        # UPDATE UI
        # ==============================

        self.ui.update()

        self.ui.health = self.player.lives
        self.ui.level = self.level_manager.current_level

        # ==============================
        # SPIKE COLLISION
        # ==============================

        for spike in self.world.spikes:

            if self.player.rect.colliderect(spike):

                self.player.take_damage()

                self.ui.health = self.player.lives

                # Game Over
                if self.player.lives <= 0:

                    self.play_music(
                        self.gameover_music,
                        False
                    )

                    self.state = "game_over"

                break

        # ==============================
        # FINISH
        # ==============================

        if self.player.rect.colliderect(self.world.finish):

            if self.level_manager.current_level < 3:

                self.level_manager.next_level()

                self.world = self.level_manager.world

                self.player.respawn()

                self.camera.x = 0

            else:

                self.state = "win"

            # ======================================
    # DRAW GAME
    # ======================================

    def draw_game(self):

        # Draw World
        self.world.draw(
            self.screen,
            self.camera
        )

        # Draw Player
        self.player.draw(
            self.screen,
            self.camera
        )

        # Draw UI
        self.ui.draw(
            self.screen,
            self.clock
        )

    # ======================================
    # MAIN LOOP
    # ======================================

    def run(self):

        # Musik menu saat game pertama dibuka
        self.play_music(self.menu_music)

        while self.running:

            # FPS
            self.clock.tick(FPS)

            # Event
            events = self.events()

            # ======================================
            # MENU
            # ======================================

            if self.state == "menu":

                action = self.menu.update(events)

                # --------------------------
                # START GAME
                # --------------------------

                if action == "game":

                    self.reset_game()

                    self.play_music(
                        self.game_music
                    )

                    self.state = "game"

                # --------------------------
                # OPEN SETTING
                # --------------------------

                elif action == "setting":

                    self.state = "setting"

                self.menu.draw(
                    self.screen
                )

            if self.state == "menu":

                action = self.menu.update(events)

                # START GAME
                if action == "game":

                    self.reset_game()

                    self.play_music(self.game_music)

                    self.state = "game"

                # WINDOWED
                elif action == "windowed":

                    self.change_display("windowed")

                # FULLSCREEN
                elif action == "fullscreen":

                    self.change_display("fullscreen")

                # RESOLUTION
                elif action.startswith("resolution_"):

                    self.change_display(action)

                self.menu.draw(self.screen)

            # ======================================
            # GAME
            # ======================================

            elif self.state == "game":

                self.update()

                self.draw_game()

                # ======================================
            # GAME OVER
            # ======================================

            elif self.state == "game_over":

                self.screen.fill((20, 20, 20))

                title = self.title_font.render(
                    "GAME OVER",
                    True,
                    RED
                )

                info = self.info_font.render(
                    "Press R to Restart | ESC to Menu",
                    True,
                    WHITE
                )

                self.screen.blit(
                    title,
                    (
                        self.screen.get_width() // 2 - title.get_width() // 2,
                        220
                    )
                )

                self.screen.blit(
                    info,
                    (
                        self.screen.get_width() // 2 - info.get_width() // 2,
                        320
                    )
                )

                keys = pygame.key.get_pressed()

                if keys[pygame.K_r]:

                    self.reset_game()

                    self.play_music(
                        self.game_music
                    )

                    self.state = "game"

            # ======================================
            # WIN
            # ======================================

            elif self.state == "win":

                self.screen.fill((25, 35, 45))

                title = self.title_font.render(
                    "YOU WIN!",
                    True,
                    GREEN
                )

                info = self.info_font.render(
                    "Press R to Play Again | ESC to Menu",
                    True,
                    WHITE
                )

                self.screen.blit(
                    title,
                    (
                        self.screen.get_width() // 2 - title.get_width() // 2,
                        220
                    )
                )

                self.screen.blit(
                    info,
                    (
                        self.screen.get_width() // 2 - info.get_width() // 2,
                        320
                    )
                )

                keys = pygame.key.get_pressed()

                if keys[pygame.K_r]:

                    self.reset_game()

                    self.play_music(
                        self.game_music
                    )

                    self.state = "game"

            # ======================================
            # UPDATE DISPLAY
            # ======================================

            pygame.display.flip()


# ======================================
# START GAME
# ======================================

if __name__ == "__main__":

    game = Game()

    game.run()