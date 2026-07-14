"""
=========================================
Chicken Crossing
asset_loader.py
-----------------------------------------
Memuat seluruh aset gambar game.
=========================================
"""

import pygame

from settings import *


class AssetLoader:

    def __init__(self):

        # =====================================
        # PLAYER
        # =====================================

        self.player_idle = self.load_image(
            PLAYER_IDLE,
            PLAYER_SIZE,
            PLAYER_SIZE
        )

        self.player_walk1 = self.load_image(
            PLAYER_WALK1,
            PLAYER_SIZE,
            PLAYER_SIZE
        )

        self.player_walk2 = self.load_image(
            PLAYER_WALK2,
            PLAYER_SIZE,
            PLAYER_SIZE
        )

        # =====================================
        # CARS
        # =====================================

        self.car_red = self.load_image(
            CAR_RED,
            CAR_WIDTH,
            CAR_HEIGHT
        )

        self.car_blue = self.load_image(
            CAR_BLUE,
            CAR_WIDTH,
            CAR_HEIGHT
        )

        self.truck = self.load_image(
            TRUCK,
            TRUCK_WIDTH,
            TRUCK_HEIGHT
        )

        # =====================================
        # TILE
        # =====================================

        self.grass = self.load_image(
            GRASS,
            TILE_SIZE,
            TILE_SIZE
        )

        self.road = self.load_image(
            ROAD,
            TILE_SIZE,
            TILE_SIZE
        )

        self.finish = self.load_image(
            FINISH,
            TILE_SIZE,
            TILE_SIZE
        )

        # =====================================
        # UI
        # =====================================

        self.heart = self.load_image(
            HEART,
            32,
            32
        )

        self.shield = self.load_image(
            SHIELD,
            32,
            32
        )

        self.speed = self.load_image(
            SPEED,
            32,
            32
        )

        self.logo = self.load_image(
            LOGO,
            350,
            150
        )

    # =====================================
    # Load Image
    # =====================================

    def load_image(self, path, width, height):
        """
        Memuat gambar kemudian mengubah ukurannya.
        """

        image = pygame.image.load(path).convert_alpha()

        image = pygame.transform.smoothscale(
            image,
            (width, height)
        )

        return image