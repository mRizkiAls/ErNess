from worlds.world import World
from worlds.world2 import World2
from worlds.world3 import World3


class LevelManager:

    def __init__(self):

        self.current_level = 1
        self.world = World()

    def next_level(self):

        self.current_level += 1

        if self.current_level == 2:
            self.world = World2()

        elif self.current_level == 3:
            self.world = World3()

    def restart(self):

        if self.current_level == 1:
            self.world = World()

        elif self.current_level == 2:
            self.world = World2()

        elif self.current_level == 3:
            self.world = World3()