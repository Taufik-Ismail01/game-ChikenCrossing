"""
=========================================
Chicken Crossing
powerup.py
-----------------------------------------
Class Power Up
=========================================
"""

import random
import pygame

from settings import *


class PowerUp(pygame.sprite.Sprite):

    def __init__(self, image, power_type):

        super().__init__()

        # =====================================
        # Data
        # =====================================

        self.image = image

        self.type = power_type

        self.rect = self.image.get_rect()

        # =====================================
        # Spawn
        # =====================================

        self.spawn_random()

    # =====================================
    # Spawn Random
    # =====================================

    def spawn_random(self):

        # Kolom acak

        self.col = random.randint(0, COLS - 1)

        # Hindari finish dan rumput bawah

        self.row = random.randint(
            TOP_GRASS_ROWS + 1,
            ROWS - BOTTOM_GRASS_ROWS - 1
        )

        self.update_position()

    # =====================================
    # Update Posisi
    # =====================================

    def update_position(self):

        self.rect.x = (
            self.col * TILE_SIZE
            + (TILE_SIZE - self.rect.width) // 2
        )

        self.rect.y = (
            self.row * TILE_SIZE
            + (TILE_SIZE - self.rect.height) // 2
        )

    # =====================================
    # Respawn
    # =====================================

    def respawn(self):

        self.spawn_random()

    # =====================================
    # Draw
    # =====================================

    def draw(self, screen):

        screen.blit(
            self.image,
            self.rect
        )