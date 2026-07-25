import pygame
from settings import *


# ======================================
# WORLD CLASS
# ======================================

class World:

    def __init__(self):

        # ======================================
        # GROUND
        # ======================================

        ground_end = 5100  # sedikit melewati pintu finish

        self.ground = pygame.Rect(

    -100,

    HEIGHT - 80,

    ground_end,

    80

)

        # ======================================
        # PLATFORM / BUILDING
        # ======================================

        self.blocks = [

            # ==================================
            # START AREA
            # ==================================

            pygame.Rect(120, HEIGHT-180, 120, 100),
            pygame.Rect(280, HEIGHT-230, 120, 150),
            pygame.Rect(460, HEIGHT-280, 120, 200),
            pygame.Rect(680, HEIGHT-220, 120, 140),
            pygame.Rect(900, HEIGHT-300, 120, 220),

            # ==================================
            # CASTLE AREA
            # ==================================

            pygame.Rect(1200, HEIGHT-260, 140, 180),
            pygame.Rect(1400, HEIGHT-340, 140, 260),
            pygame.Rect(1620, HEIGHT-260, 140, 180),

            # ==================================
            # PARKOUR
            # ==================================

            pygame.Rect(1880, HEIGHT-180, 100, 100),
            pygame.Rect(2050, HEIGHT-250, 100, 170),
            pygame.Rect(2220, HEIGHT-320, 100, 240),

            # ==================================
            # MAIN TOWER
            # ==================================

            pygame.Rect(2480, HEIGHT-500, 180, 420),

            # ==================================
            # BROKEN BRIDGE
            # ==================================

            pygame.Rect(2780, HEIGHT-220, 100, 30),
            pygame.Rect(2940, HEIGHT-260, 100, 30),
            pygame.Rect(3100, HEIGHT-220, 100, 30),
            pygame.Rect(3260, HEIGHT-180, 100, 30),

            # ==================================
            # FLOATING PLATFORM
            # ==================================

            pygame.Rect(3500, HEIGHT-260, 120, 30),
            pygame.Rect(3700, HEIGHT-330, 120, 30),
            pygame.Rect(3900, HEIGHT-260, 120, 30),
            pygame.Rect(4100, HEIGHT-330, 120, 30),

            # ==================================
            # LAST CASTLE
            # ==================================

            pygame.Rect(4350, HEIGHT-320, 180, 240),

            # ==================================
            # FINISH
            # ==================================

            pygame.Rect(4700, HEIGHT-260, 140, 180)

        ]

        # ======================================
        # COINS
        # ======================================

        self.coins = []

        for block in self.blocks:

            self.coins.append(

                pygame.Rect(

                    block.centerx - 10,

                    block.top - 35,

                    20,

                    20

                )

            )

        # ======================================
        # WINDOWS
        # ======================================

        self.windows = [

            pygame.Rect(140, HEIGHT-170, 20, 25),
            pygame.Rect(300, HEIGHT-220, 20, 25),
            pygame.Rect(480, HEIGHT-270, 20, 25),

            pygame.Rect(1230, HEIGHT-230, 22, 28),
            pygame.Rect(1430, HEIGHT-310, 22, 28),
            pygame.Rect(1650, HEIGHT-230, 22, 28),

            pygame.Rect(2520, HEIGHT-460, 24, 30),
            pygame.Rect(2580, HEIGHT-460, 24, 30),

            pygame.Rect(4400, HEIGHT-280, 22, 28)

        ]

        # ======================================
        # TORCH
        # ======================================

        self.torches = [

            pygame.Rect(1320, HEIGHT-220, 10, 30),
            pygame.Rect(1700, HEIGHT-220, 10, 30),
            pygame.Rect(2590, HEIGHT-420, 10, 30),
            pygame.Rect(4760, HEIGHT-220, 10, 30)

        ]

        # ======================================
        # SPIKES
        # ======================================

        self.spikes = [

            pygame.Rect(1780, HEIGHT-120, 40, 40),
            pygame.Rect(1820, HEIGHT-120, 40, 40),

            pygame.Rect(3340, HEIGHT-120, 40, 40),
            pygame.Rect(3380, HEIGHT-120, 40, 40),
            pygame.Rect(3420, HEIGHT-120, 40, 40),

            pygame.Rect(4540, HEIGHT-120, 40, 40),
            pygame.Rect(4580, HEIGHT-120, 40, 40)

        ]

        # ======================================
        # FINISH DOOR
        # ======================================

        self.finish = pygame.Rect(

            4750,

            HEIGHT - 340,

            40,

            80

        )

        # ======================================
        # DECORATION
        # ======================================

        self.grass = []

        for x in range(0, WORLD_WIDTH, 30):

            self.grass.append(

                pygame.Rect(

                    x,

                    HEIGHT - 90,

                    8,

                    10

                )

            )

        self.rocks = [

            pygame.Rect(650, HEIGHT-92, 12, 8),
            pygame.Rect(1520, HEIGHT-92, 15, 10),
            pygame.Rect(2700, HEIGHT-92, 14, 9),
            pygame.Rect(3600, HEIGHT-92, 12, 8),
            pygame.Rect(4450, HEIGHT-92, 14, 10)

        ]
            # ======================================
    # DRAW WORLD
    # ======================================

    def draw(self, screen, camera):

        # ======================================
        # BACKGROUND
        # ======================================

        screen.fill(SKY)

        # ======================================
        # MOON
        # ======================================

        pygame.draw.circle(
            screen,
            MOON,
            (1050, 100),
            35
        )

        pygame.draw.circle(
            screen,
            (210, 210, 255),
            (1050, 100),
            55,
            2
        )

        # ======================================
        # STARS
        # ======================================

        stars = [

            (100, 60),
            (220, 120),
            (360, 80),
            (500, 140),
            (640, 70),
            (820, 110),
            (980, 50),
            (1120, 130)

        ]

        for star in stars:

            pygame.draw.circle(

                screen,

                WHITE,

                star,

                2

            )

        # ======================================
        # GROUND
        # ======================================

        pygame.draw.rect(

            screen,

            GROUND,

            camera.apply(self.ground)

        )

        pygame.draw.line(

            screen,

            (70, 70, 70),

            (-camera.x, HEIGHT-80),

            (WORLD_WIDTH-camera.x, HEIGHT-80),

            3

        )

        # ======================================
        # GRASS
        # ======================================

        for grass in self.grass:

            x = grass.x - camera.x

            pygame.draw.line(

                screen,

                (50,180,50),

                (x, grass.y+10),

                (x+2, grass.y),

                2

            )

            pygame.draw.line(

                screen,

                (80,220,80),

                (x+4, grass.y+10),

                (x+6, grass.y),

                2

            )

        # ======================================
        # ROCKS
        # ======================================

        for rock in self.rocks:

            pygame.draw.ellipse(

                screen,

                (120,120,120),

                camera.apply(rock)

            )

        # ======================================
        # COINS
        # ======================================

        for coin in self.coins:

            pygame.draw.circle(

                screen,

                (255,215,0),

                (

                    coin.centerx-camera.x,

                    coin.centery

                ),

                10

            )

            pygame.draw.circle(

                screen,

                (255,255,180),

                (

                    coin.centerx-camera.x,

                    coin.centery

                ),

                10,

                2

            )
                    # ======================================
        # BUILDING
        # ======================================

        for block in self.blocks:

            draw = camera.apply(block)

            # Badan bangunan
            pygame.draw.rect(
                screen,
                STONE,
                draw
            )

            # Outline
            pygame.draw.rect(
                screen,
                (55, 55, 55),
                draw,
                2
            )

            # ==================================
            # BRICK TEXTURE
            # ==================================

            brick = 20

            # Garis horizontal
            for y in range(block.y + brick, block.bottom, brick):

                pygame.draw.line(
                    screen,
                    (90, 90, 90),
                    (block.x - camera.x, y),
                    (block.right - camera.x, y),
                    1
                )

            # Garis vertikal (selang-seling)
            row = 0

            for y in range(block.y, block.bottom, brick):

                offset = 0

                if row % 2 == 1:
                    offset = brick // 2

                for x in range(
                    block.x + offset,
                    block.right,
                    brick
                ):

                    pygame.draw.line(
                        screen,
                        (90, 90, 90),
                        (x - camera.x, y),
                        (x - camera.x, min(y + brick, block.bottom)),
                        1
                    )

                row += 1

            # ==================================
            # CASTLE ROOF
            # ==================================

            if block.height >= 120:

                size = 18

                for i in range(block.width // size):

                    if i % 2 == 0:

                        roof = pygame.Rect(
                            block.x + i * size,
                            block.y - 12,
                            size,
                            12
                        )

                        pygame.draw.rect(
                            screen,
                            STONE,
                            camera.apply(roof)
                        )

                        pygame.draw.rect(
                            screen,
                            (55,55,55),
                            camera.apply(roof),
                            1
                        )

        # ======================================
        # WINDOWS
        # ======================================

        for window in self.windows:

            w = camera.apply(window)

            pygame.draw.rect(
                screen,
                WINDOW,
                w
            )

            pygame.draw.rect(
                screen,
                BLACK,
                w,
                2
            )

            # Bingkai
            pygame.draw.line(
                screen,
                (230,230,230),
                (w.centerx, w.top),
                (w.centerx, w.bottom),
                1
            )

            pygame.draw.line(
                screen,
                (230,230,230),
                (w.left, w.centery),
                (w.right, w.centery),
                1
            )

        # ======================================
        # TORCH
        # ======================================

        flicker = (pygame.time.get_ticks() // 120) % 4

        for torch in self.torches:

            t = camera.apply(torch)

            # Tiang obor
            pygame.draw.rect(
                screen,
                (90, 60, 30),
                t
            )

            # Api
            flame = pygame.Rect(
                t.x - 4,
                t.y - 8,
                18,
                14 + flicker
            )

            pygame.draw.ellipse(
                screen,
                TORCH,
                flame
            )

            # Cahaya
            pygame.draw.circle(
                screen,
                (255,220,120),
                flame.center,
                14,
                1
            )
                    # ======================================
        # SPIKES
        # ======================================

        for spike in self.spikes:

            x = spike.x - camera.x
            y = spike.y

            # Alas spike
            pygame.draw.rect(
                screen,
                (90, 90, 90),
                (x, y + 34, 40, 6)
            )

            # 4 buah duri
            for i in range(4):

                pygame.draw.polygon(

                    screen,

                    (180, 180, 180),

                    [

                        (x + i * 10, y + 40),
                        (x + i * 10 + 5, y),
                        (x + i * 10 + 10, y + 40)

                    ]

                )

                pygame.draw.line(

                    screen,

                    (230,230,230),

                    (x+i*10+5,y),

                    (x+i*10+5,y+40),

                    1

                )

        # ======================================
        # FINISH DOOR
        # ======================================

        door = camera.apply(self.finish)

        # Cahaya pintu
        glow = pygame.Surface((80,120), pygame.SRCALPHA)

        pygame.draw.ellipse(

            glow,

            (255,255,120,60),

            (0,0,80,120)

        )

        screen.blit(

            glow,

            (door.x-20, door.y-20)

        )

        # Badan pintu
        pygame.draw.rect(

            screen,

            (95,55,25),

            door,

            border_radius=5

        )

        pygame.draw.rect(

            screen,

            (40,20,10),

            door,

            2,

            border_radius=5

        )

        # Isi pintu
        pygame.draw.rect(

            screen,

            (255,230,120),

            (

                door.x+8,

                door.y+10,

                24,

                60

            )

        )

        # Gagang pintu
        pygame.draw.circle(

            screen,

            (255,215,0),

            (

                door.x+30,

                door.y+40

            ),

            3

        )

        # ======================================
        # SHADOW
        # ======================================

        shadow = pygame.Surface(

            (WIDTH, HEIGHT),

            pygame.SRCALPHA

        )

        shadow.fill((0,0,0,35))

        screen.blit(

            shadow,

            (0,0)

        )