import pygame

from settings import *


class World2:

    def __init__(self):

        # ======================================
        # WORLD SIZE
        # ======================================

        self.world_end = 5200

        ground_end = self.world_end + 300

        self.ground = pygame.Rect(
            -100,
            HEIGHT - 80,
            ground_end,
            GROUND_HEIGHT
        )

        # ======================================
        # BLOCK
        # ======================================

        self.blocks = [

            # Spawn Area
            pygame.Rect(250, HEIGHT - 180, 140, 100),

            # Batu
            pygame.Rect(650, HEIGHT - 220, 160, 30),

            pygame.Rect(1000, HEIGHT - 300, 160, 30),

            pygame.Rect(1400, HEIGHT - 240, 180, 30),

            # Pohon
            pygame.Rect(1850, HEIGHT - 340, 180, 30),

            pygame.Rect(2300, HEIGHT - 430, 180, 30),

            # Tebing
            pygame.Rect(2850, HEIGHT - 260, 220, 35),

            pygame.Rect(3350, HEIGHT - 360, 200, 35),

            pygame.Rect(3900, HEIGHT - 250, 220, 35),

            pygame.Rect(4450, HEIGHT - 330, 220, 35),
        ]

        # ======================================
        # COIN
        # ======================================

        self.coins = [

            pygame.Rect(700, HEIGHT - 270, 20, 20),

            pygame.Rect(1050, HEIGHT - 350, 20, 20),

            pygame.Rect(1480, HEIGHT - 290, 20, 20),

            pygame.Rect(1910, HEIGHT - 390, 20, 20),

            pygame.Rect(2360, HEIGHT - 480, 20, 20),

            pygame.Rect(2920, HEIGHT - 310, 20, 20),

            pygame.Rect(3420, HEIGHT - 410, 20, 20),

            pygame.Rect(3970, HEIGHT - 300, 20, 20),

            pygame.Rect(4520, HEIGHT - 380, 20, 20),
        ]

            # ======================================
        # SPIKES
        # ======================================

        self.spikes = [

            pygame.Rect(880, HEIGHT - 95, 35, 15),

            pygame.Rect(915, HEIGHT - 95, 35, 15),

            pygame.Rect(950, HEIGHT - 95, 35, 15),

            pygame.Rect(2500, HEIGHT - 95, 35, 15),

            pygame.Rect(2535, HEIGHT - 95, 35, 15),

            pygame.Rect(2570, HEIGHT - 95, 35, 15),

            pygame.Rect(4200, HEIGHT - 95, 35, 15),

            pygame.Rect(4235, HEIGHT - 95, 35, 15),

            pygame.Rect(4270, HEIGHT - 95, 35, 15)

        ]

        # ======================================
        # TREES
        # ======================================

        self.trees = [

            (500, HEIGHT - 80),

            (1250, HEIGHT - 80),

            (2100, HEIGHT - 80),

            (3200, HEIGHT - 80),

            (4700, HEIGHT - 80)

        ]

        # ======================================
        # RIVER
        # ======================================

        self.rivers = [

    pygame.Rect(
        1500,
        HEIGHT - 15,
        300,
        15
    ),

    pygame.Rect(
        3600,
        HEIGHT - 15,
        280,
        15
    )

]

        # ======================================
        # FINISH
        # ======================================

        self.finish = pygame.Rect(

            4950,

            HEIGHT - 260,

            60,

            180

        )

        # ======================================
    # DRAW
    # ======================================

    def draw(self, screen, camera):

        # ======================================
        # BACKGROUND
        # ======================================

        screen.fill((120, 200, 255))

        # Matahari
        pygame.draw.circle(
            screen,
            (255, 220, 0),
            (1050, 100),
            45
        )

        # Awan
        clouds = [

            (180, 100),
            (420, 70),
            (700, 120),
            (980, 80)

        ]

        for x, y in clouds:

            pygame.draw.circle(screen, WHITE, (x, y), 25)
            pygame.draw.circle(screen, WHITE, (x + 25, y), 30)
            pygame.draw.circle(screen, WHITE, (x + 50, y), 25)

        # ======================================
        # GROUND
        # ======================================

        pygame.draw.rect(

            screen,

            (90, 180, 75),

            (

                self.ground.x - camera.x,

                self.ground.y,

                self.ground.width,

                self.ground.height

            )

        )

        # ======================================
        # RIVER
        # ======================================

        for river in self.rivers:

            pygame.draw.rect(

                screen,

                (40, 130, 255),

                (

                    river.x - camera.x,

                    river.y,

                    river.width,

                    river.height

                )

            )

        # ======================================
        # BLOCK
        # ======================================

        for block in self.blocks:

            pygame.draw.rect(

                screen,

                (130, 110, 90),

                (

                    block.x - camera.x,

                    block.y,

                    block.width,

                    block.height

                )

            )

        # ======================================
        # TREE
        # ======================================

        for x, y in self.trees:

            # Batang
            pygame.draw.rect(

                screen,

                (110, 70, 30),

                (

                    x - camera.x,

                    y - 120,

                    25,

                    120

                )

            )

            # Daun
            pygame.draw.circle(

                screen,

                (40, 150, 40),

                (

                    x + 12 - camera.x,

                    y - 150

                ),

                40

            )

            # ======================================
        # COIN
        # ======================================

        for coin in self.coins:

            pygame.draw.circle(

                screen,

                (255, 215, 0),

                (

                    coin.centerx - camera.x,

                    coin.centery

                ),

                10

            )

            pygame.draw.circle(

                screen,

                (255, 255, 120),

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

                (170, 170, 170),

                [

                    (x, y + spike.height),
                    (x + spike.width // 2, y),
                    (x + spike.width, y + spike.height)

                ]

            )

        # ======================================
        # FINISH
        # ======================================

        # Tiang
        pygame.draw.rect(

            screen,

            (120, 120, 120),

            (

                self.finish.x - camera.x,

                self.finish.y,

                8,

                self.finish.height

            )

        )

        # Bendera
        pygame.draw.polygon(

            screen,

            (255, 60, 60),

            [

                (self.finish.x + 8 - camera.x, self.finish.y),

                (self.finish.x + 70 - camera.x, self.finish.y + 25),

                (self.finish.x + 8 - camera.x, self.finish.y + 50)

            ]

        )

        # ======================================
        # WORLD LIMIT
        # ======================================

        pygame.draw.line(

            screen,

            (255, 0, 0),

            (

                self.world_end - camera.x,

                0

            ),

            (

                self.world_end - camera.x,

                HEIGHT

            ),

            2

        )


            # ======================================
        # FLOWERS
        # ======================================

        flowers = [

            (350, HEIGHT - 82),
            (900, HEIGHT - 82),
            (1700, HEIGHT - 82),
            (2750, HEIGHT - 82),
            (3650, HEIGHT - 82),
            (4550, HEIGHT - 82)

        ]

        for x, y in flowers:

            # Batang
            pygame.draw.line(

                screen,

                (30, 150, 30),

                (x - camera.x, y),

                (x - camera.x, y - 12),

                2

            )

            # Kelopak
            pygame.draw.circle(

                screen,

                (255, 80, 180),

                (x - camera.x, y - 15),

                4

            )

            # Tengah bunga
            pygame.draw.circle(

                screen,

                (255, 230, 0),

                (x - camera.x, y - 15),

                2

            )

        # ======================================
        # GRASS
        # ======================================

        for x in range(0, self.world_end, 18):

            pygame.draw.line(

                screen,

                (40, 170, 40),

                (x - camera.x, HEIGHT - 80),

                (x - camera.x + 3, HEIGHT - 90),

                2

            )

        # ======================================
        # SMALL ROCKS
        # ======================================

        rocks = [

            (700, HEIGHT - 82),
            (1500, HEIGHT - 82),
            (2450, HEIGHT - 82),
            (3400, HEIGHT - 82),
            (4300, HEIGHT - 82)

        ]

        for x, y in rocks:

            pygame.draw.ellipse(

                screen,

                (120, 120, 120),

                (

                    x - camera.x,

                    y,

                    20,

                    10

                )

            )

        # ======================================
        # BIRDS
        # ======================================

        birds = [

            (250, 120),
            (600, 90),
            (950, 140),
            (1450, 110)

        ]

        for x, y in birds:

            pygame.draw.arc(

                screen,

                BLACK,

                (x - camera.x, y, 15, 10),

                3.14,

                6.28,

                2

            )

            pygame.draw.arc(

                screen,

                BLACK,

                (x + 12 - camera.x, y, 15, 10),

                3.14,

                6.28,

                2

            )