import pygame

from settings import *


class World3:

    def __init__(self):

        # ======================================
        # WORLD SIZE
        # ======================================

        self.world_end = 5600

        ground_end = self.world_end + 300

        self.ground = pygame.Rect(

            -100,

            HEIGHT - 80,

            ground_end,

            GROUND_HEIGHT

        )

        # ======================================
        # PLATFORM
        # ======================================

        self.blocks = [

            # Spawn
            pygame.Rect(200, HEIGHT - 180, 150, 100),

            # Floating Rock
            pygame.Rect(700, HEIGHT - 260, 180, 30),

            pygame.Rect(1150, HEIGHT - 350, 170, 30),

            pygame.Rect(1650, HEIGHT - 240, 180, 30),

            pygame.Rect(2150, HEIGHT - 430, 180, 30),

            pygame.Rect(2700, HEIGHT - 300, 200, 30),

            pygame.Rect(3300, HEIGHT - 430, 200, 30),

            pygame.Rect(3900, HEIGHT - 250, 200, 30),

            pygame.Rect(4550, HEIGHT - 420, 220, 30),

            pygame.Rect(5150, HEIGHT - 260, 180, 30)

        ]

        # ======================================
        # COIN
        # ======================================

        self.coins = [

            pygame.Rect(760, HEIGHT - 310, 20, 20),

            pygame.Rect(1210, HEIGHT - 400, 20, 20),

            pygame.Rect(1710, HEIGHT - 290, 20, 20),

            pygame.Rect(2210, HEIGHT - 480, 20, 20),

            pygame.Rect(2770, HEIGHT - 350, 20, 20),

            pygame.Rect(3370, HEIGHT - 480, 20, 20),

            pygame.Rect(3970, HEIGHT - 300, 20, 20),

            pygame.Rect(4620, HEIGHT - 470, 20, 20),

            pygame.Rect(5220, HEIGHT - 310, 20, 20)

        ]


                # ======================================
        # LAVA
        # ======================================

        self.lava = [

            pygame.Rect(
                900,
                HEIGHT - 40,
                350,
                40
            ),

            pygame.Rect(
                1850,
                HEIGHT - 40,
                450,
                40
            ),

            pygame.Rect(
                3100,
                HEIGHT - 40,
                500,
                40
            ),

            pygame.Rect(
                4300,
                HEIGHT - 40,
                600,
                40
            )

        ]

        # ======================================
        # SPIKES
        # ======================================

        self.spikes = [

            pygame.Rect(620, HEIGHT - 95, 35, 15),
            pygame.Rect(655, HEIGHT - 95, 35, 15),
            pygame.Rect(690, HEIGHT - 95, 35, 15),

            pygame.Rect(1500, HEIGHT - 95, 35, 15),
            pygame.Rect(1535, HEIGHT - 95, 35, 15),
            pygame.Rect(1570, HEIGHT - 95, 35, 15),

            pygame.Rect(2850, HEIGHT - 95, 35, 15),
            pygame.Rect(2885, HEIGHT - 95, 35, 15),
            pygame.Rect(2920, HEIGHT - 95, 35, 15),

            pygame.Rect(4100, HEIGHT - 95, 35, 15),
            pygame.Rect(4135, HEIGHT - 95, 35, 15),
            pygame.Rect(4170, HEIGHT - 95, 35, 15)

        ]

        # ======================================
        # TORCH
        # ======================================

        self.torches = [

            (420, HEIGHT - 80),

            (1350, HEIGHT - 80),

            (2500, HEIGHT - 80),

            (3800, HEIGHT - 80),

            (5100, HEIGHT - 80)

        ]

        # ======================================
        # SKULL
        # ======================================

        self.skulls = [

            (980, HEIGHT - 82),

            (2300, HEIGHT - 82),

            (3500, HEIGHT - 82),

            (4700, HEIGHT - 82)

        ]

        # ======================================
        # FINISH PORTAL
        # ======================================

        self.finish = pygame.Rect(

            5400,

            HEIGHT - 280,

            60,

            200

        )


        # ======================================
    # DRAW
    # ======================================

    def draw(self, screen, camera):

        # ======================================
        # BACKGROUND
        # ======================================

        screen.fill((45, 0, 0))

        # Bulan Merah
        pygame.draw.circle(

            screen,

            (220, 40, 40),

            (1040, 110),

            45

        )

        # Gunung
        mountains = [

            (150, HEIGHT - 80),

            (550, HEIGHT - 80),

            (950, HEIGHT - 80),

            (1350, HEIGHT - 80)

        ]

        for x, y in mountains:

            pygame.draw.polygon(

                screen,

                (55, 55, 55),

                [

                    (x - camera.x, y),

                    (x + 130 - camera.x, y - 230),

                    (x + 260 - camera.x, y)

                ]

            )

        # ======================================
        # GROUND
        # ======================================

        pygame.draw.rect(

            screen,

            (35, 35, 35),

            (

                self.ground.x - camera.x,

                self.ground.y,

                self.ground.width,

                self.ground.height

            )

        )

        # ======================================
        # LAVA
        # ======================================

        for lava in self.lava:

            pygame.draw.rect(

                screen,

                (255, 80, 0),

                (

                    lava.x - camera.x,

                    lava.y,

                    lava.width,

                    lava.height

                )

            )

            pygame.draw.rect(

                screen,

                (255, 180, 0),

                (

                    lava.x - camera.x,

                    lava.y,

                    lava.width,

                    8

                )

            )

        # ======================================
        # BLOCK
        # ======================================

        for block in self.blocks:

            pygame.draw.rect(

                screen,

                (70, 70, 70),

                (

                    block.x - camera.x,

                    block.y,

                    block.width,

                    block.height

                )

            )

            pygame.draw.rect(

                screen,

                BLACK,

                (

                    block.x - camera.x,

                    block.y,

                    block.width,

                    block.height

                ),

                2

            )


            # ======================================
        # COINS
        # ======================================

        for coin in self.coins:

            pygame.draw.circle(

                screen,

                (255, 60, 0),

                (

                    coin.centerx - camera.x,

                    coin.centery

                ),

                10

            )

            pygame.draw.circle(

                screen,

                (255, 220, 0),

                (

                    coin.centerx - camera.x,

                    coin.centery

                ),

                4

            )

        # ======================================
        # SPIKES
        # ======================================

        for spike in self.spikes:

            x = spike.x - camera.x
            y = spike.y

            pygame.draw.polygon(

                screen,

                (180, 180, 180),

                [

                    (x, y + spike.height),

                    (x + spike.width // 2, y),

                    (x + spike.width, y + spike.height)

                ]

            )

        # ======================================
        # TORCHES
        # ======================================

        for x, y in self.torches:

            # Tiang
            pygame.draw.rect(

                screen,

                (100, 60, 30),

                (

                    x - camera.x,

                    y - 35,

                    8,

                    35

                )

            )

            # Api luar
            pygame.draw.circle(

                screen,

                (255, 80, 0),

                (

                    x + 4 - camera.x,

                    y - 45

                ),

                10

            )

            # Api dalam
            pygame.draw.circle(

                screen,

                (255, 220, 0),

                (

                    x + 4 - camera.x,

                    y - 45

                ),

                5

            )

        # ======================================
        # SKULLS
        # ======================================

        for x, y in self.skulls:

            pygame.draw.circle(

                screen,

                (230, 230, 230),

                (

                    x - camera.x,

                    y - 8

                ),

                12

            )

            pygame.draw.circle(

                screen,

                BLACK,

                (

                    x - 4 - camera.x,

                    y - 10

                ),

                2

            )

            pygame.draw.circle(

                screen,

                BLACK,

                (

                    x + 4 - camera.x,

                    y - 10

                ),

                2

            )

            pygame.draw.rect(

                screen,

                BLACK,

                (

                    x - 4 - camera.x,

                    y,

                    8,

                    3

                )

            )

        # ======================================
        # FINISH PORTAL
        # ======================================

        pygame.draw.ellipse(

            screen,

            (120, 0, 255),

            (

                self.finish.x - camera.x,

                self.finish.y,

                self.finish.width,

                self.finish.height

            )

        )

        pygame.draw.ellipse(

            screen,

            (180, 80, 255),

            (

                self.finish.x + 8 - camera.x,

                self.finish.y + 12,

                self.finish.width - 16,

                self.finish.height - 24

            ),

            3

        )


            # ======================================
        # SMOKE
        # ======================================

        smoke = [

            (400, 180),
            (850, 140),
            (1500, 170),
            (2300, 130),
            (3200, 160),
            (4200, 150),
            (5000, 180)

        ]

        for x, y in smoke:

            pygame.draw.circle(

                screen,

                (90, 90, 90),

                (

                    x - camera.x,

                    y

                ),

                18

            )

            pygame.draw.circle(

                screen,

                (70, 70, 70),

                (

                    x + 15 - camera.x,

                    y - 12

                ),

                12

            )

        # ======================================
        # LAVA SPARK
        # ======================================

        sparks = [

            (950, HEIGHT - 45),
            (2050, HEIGHT - 35),
            (3300, HEIGHT - 40),
            (4700, HEIGHT - 42)

        ]

        for x, y in sparks:

            pygame.draw.circle(

                screen,

                (255, 255, 0),

                (

                    x - camera.x,

                    y

                ),

                3

            )

            pygame.draw.circle(

                screen,

                (255, 120, 0),

                (

                    x + 10 - camera.x,

                    y - 8

                ),

                2

            )

            pygame.draw.circle(

                screen,

                (255, 80, 0),

                (

                    x - 8 - camera.x,

                    y - 5

                ),

                2

            )

        # ======================================
        # GROUND CRACK
        # ======================================

        for x in range(0, self.world_end, 40):

            pygame.draw.line(

                screen,

                (120, 20, 20),

                (

                    x - camera.x,

                    HEIGHT - 80

                ),

                (

                    x + 15 - camera.x,

                    HEIGHT - 70

                ),

                2

            )

        # ======================================
        # WORLD LIMIT
        # ======================================

        pygame.draw.line(

            screen,

            RED,

            (

                self.world_end - camera.x,

                0

            ),

            (

                self.world_end - camera.x,

                HEIGHT

            ),

            3

        )