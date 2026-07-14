"""
=========================================
Chicken Crossing
car.py
-----------------------------------------
Class Kendaraan
=========================================
"""

import random
import pygame

from settings import *


class Car(pygame.sprite.Sprite):

    def __init__(
        self,
        image,
        lane,
        speed,
        direction,
        start_x=None
    ):

        super().__init__()

        # =====================================
        # Putar gambar agar horizontal
        # =====================================

        image = pygame.transform.rotate(image, -90)

        self.direction = direction

        # =====================================
        # Arah gambar
        # =====================================

        if self.direction == "left":

            # Mobil menghadap kiri
            self.image = pygame.transform.flip(
                image,
                True,
                False
            )

        else:

            # Mobil menghadap kanan
            self.image = image

        self.rect = self.image.get_rect()

        self.lane = lane
        self.speed = speed

        # =====================================
        # Posisi Y sesuai jalur
        # =====================================

        self.rect.y = (
            lane * TILE_SIZE +
            (TILE_SIZE - self.rect.height) // 2
        )

        # =====================================
        # Posisi awal
        # =====================================

        if start_x is not None:

            # Digunakan jika ingin mobil langsung
            # muncul di layar saat game dimulai.
            self.rect.x = start_x

        else:

            if self.direction == "right":

                self.rect.x = random.randint(
                    -SCREEN_WIDTH,
                    -100
                )

            else:

                self.rect.x = random.randint(
                    SCREEN_WIDTH + 100,
                    SCREEN_WIDTH * 2
                )

    # =====================================
    # Update
    # =====================================

    def update(self):

        if self.direction == "right":

            self.rect.x += self.speed

            # Keluar kanan -> muncul dari kiri
            if self.rect.left > SCREEN_WIDTH:

                self.rect.right = 0

        else:

            self.rect.x -= self.speed

            # Keluar kiri -> muncul dari kanan
            if self.rect.right < 0:

                self.rect.left = SCREEN_WIDTH

    # =====================================
    # Draw
    # =====================================

    def draw(self, screen):

        screen.blit(
            self.image,
            self.rect
        )