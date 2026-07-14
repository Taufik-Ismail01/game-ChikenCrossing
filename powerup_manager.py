"""
=========================================
Chicken Crossing
powerup_manager.py
-----------------------------------------
Mengatur seluruh Power Up
=========================================
"""

import random
import pygame

from powerup import PowerUp


class PowerUpManager:

    def __init__(self, assets):

        self.assets = assets

        # =====================================
        # Sprite Group
        # =====================================

        self.powerups = pygame.sprite.Group()

    # =====================================
    # Spawn Power Up
    # =====================================

    def spawn(self):

        # Hapus power up sebelumnya

        self.powerups.empty()

        # Pilih jenis power up secara acak

        power_type = random.choice(

            [

                "shield",

                "speed",

                "life"

            ]

        )

        # Tentukan gambar

        if power_type == "shield":

            image = self.assets.shield

        elif power_type == "speed":

            image = self.assets.speed

        else:

            image = self.assets.heart

        # Buat Power Up

        powerup = PowerUp(

            image,

            power_type

        )

        # Tambahkan ke group

        self.powerups.add(

            powerup

        )

    # =====================================
    # Update
    # =====================================

    def update(self):

        # Saat ini Power Up diam,
        # jadi belum ada proses update.

        pass

    # =====================================
    # Draw
    # =====================================

    def draw(self, screen):

        self.powerups.draw(screen)

    # =====================================
    # Mengambil Power Up
    # =====================================

    def collect(self, player):

        """
        Mengembalikan object Power Up
        jika player mengambilnya.
        """

        return pygame.sprite.spritecollideany(

            player,

            self.powerups

        )

    # =====================================
    # Hapus Semua
    # =====================================

    def clear(self):

        self.powerups.empty()

    # =====================================
    # Respawn
    # =====================================

    def respawn(self):

        self.spawn()