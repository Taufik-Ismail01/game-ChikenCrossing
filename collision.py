"""
=========================================
Chicken Crossing
collision.py
-----------------------------------------
Mengatur semua collision dalam game
=========================================
"""

import pygame


class CollisionManager:
    """
    Kelas untuk menangani seluruh proses collision.
    """

    # =====================================
    # Collision Player vs Car
    # =====================================

    @staticmethod
    def check_player_hit(player, cars):
        """
        Mengembalikan True jika player
        bertabrakan dengan salah satu mobil.
        """

        return pygame.sprite.spritecollideany(
            player,
            cars
        ) is not None

    # =====================================
    # Collision Player vs Power Up
    # =====================================

    @staticmethod
    def check_powerup(player, powerups):
        """
        Mengembalikan object PowerUp
        jika player mengambil power up.
        """

        return pygame.sprite.spritecollideany(
            player,
            powerups
        )

    # =====================================
    # Collision Finish
    # =====================================

    @staticmethod
    def check_finish(player):
        """
        Player dianggap mencapai finish
        jika berada pada baris paling atas.
        """

        return player.row == 0

    # =====================================
    # Collision Keluar Layar
    # =====================================

    @staticmethod
    def out_of_screen(sprite, width):
        """
        Mengecek apakah sprite
        sudah keluar dari layar.
        """

        if sprite.rect.right < 0:
            return True

        if sprite.rect.left > width:
            return True

        return False