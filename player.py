"""
=========================================
Chicken Crossing
player.py
-----------------------------------------
Class Player
=========================================
"""

import pygame

from settings import *


class Player(pygame.sprite.Sprite):

    def __init__(self, assets):

        super().__init__()

        self.assets = assets

        # =====================================
        # Sprite
        # =====================================

        self.idle = assets.player_idle

        self.walk_frames = [

            assets.player_walk1,

            assets.player_walk2

        ]

        self.image = self.idle

        # =====================================
        # Posisi Grid
        # =====================================

        self.col = PLAYER_START_COL

        self.row = PLAYER_START_ROW

        self.rect = self.image.get_rect()

        self.update_position()

        # =====================================
        # Gerakan
        # =====================================

        self.move_delay = NORMAL_MOVE_DELAY

        self.last_move = 0

        # =====================================
        # Animasi
        # =====================================

        self.frame_index = 0

        self.facing_right = True

    # =====================================
    # Update Posisi Pixel
    # =====================================

    def update_position(self):

        self.rect.x = (
            self.col * TILE_SIZE
            + (TILE_SIZE - PLAYER_SIZE) // 2
        )

        self.rect.y = (
            self.row * TILE_SIZE
            + (TILE_SIZE - PLAYER_SIZE) // 2
        )

    # =====================================
    # Reset Posisi
    # =====================================

    def reset(self):

        self.col = PLAYER_START_COL

        self.row = PLAYER_START_ROW

        self.image = self.idle

        self.update_position()

    # =====================================
    # Animasi Jalan
    # =====================================

    def play_walk_animation(self):

        frame = self.walk_frames[self.frame_index]

        self.frame_index += 1

        if self.frame_index >= len(self.walk_frames):

            self.frame_index = 0

        if self.facing_right:

            self.image = frame

        else:

            self.image = pygame.transform.flip(

                frame,

                True,

                False

            )

    # =====================================
    # Idle
    # =====================================

    def set_idle(self):

        if self.facing_right:

            self.image = self.idle

        else:

            self.image = pygame.transform.flip(

                self.idle,

                True,

                False

            )

    # =====================================
    # Gerakan Player
    # =====================================

    def update(self):

        now = pygame.time.get_ticks()

        keys = pygame.key.get_pressed()

        if now - self.last_move < self.move_delay:

            return

        moved = False

        # -------------------------------
        # Kiri
        # -------------------------------

        if keys[pygame.K_LEFT]:

            if self.col > 0:

                self.col -= 1

                self.facing_right = False

                moved = True

        # -------------------------------
        # Kanan
        # -------------------------------

        elif keys[pygame.K_RIGHT]:

            if self.col < COLS - 1:

                self.col += 1

                self.facing_right = True

                moved = True

        # -------------------------------
        # Atas
        # -------------------------------

        elif keys[pygame.K_UP]:

            if self.row > 0:

                self.row -= 1

                moved = True

        # -------------------------------
        # Bawah
        # -------------------------------

        elif keys[pygame.K_DOWN]:

            if self.row < ROWS - 1:

                self.row += 1

                moved = True

        # -------------------------------
        # Jika Bergerak
        # -------------------------------

        if moved:

            self.last_move = now

            self.play_walk_animation()

            self.update_position()

        else:

            self.set_idle()

    # =====================================
    # Draw
    # =====================================

    def draw(self, screen):

        screen.blit(

            self.image,

            self.rect

        )