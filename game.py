"""
=========================================
Chicken Crossing
game.py
-----------------------------------------
Mengatur jalannya permainan
=========================================
"""

import pygame

from settings import *
from asset_loader import AssetLoader
from player import Player
from car import Car
from collision import CollisionManager
from level import LevelManager
from powerup_manager import PowerUpManager


class Game:

    # =====================================
    # Constructor
    # =====================================

    def __init__(self, screen):

        self.screen = screen

        # =====================================
        # Asset
        # =====================================

        self.assets = AssetLoader()

        # =====================================
        # Player
        # =====================================

        self.player = Player(self.assets)

        # =====================================
        # Level
        # =====================================

        self.level_manager = LevelManager()

        # =====================================
        # Cars
        # =====================================

        self.cars = pygame.sprite.Group()

        self.create_cars()

        # =====================================
        # Power Up
        # =====================================

        self.powerup_manager = PowerUpManager(
            self.assets
        )

        self.powerup_manager.spawn()

        self.shield_active = False

        self.speed_active = False

        self.speed_end_time = 0

        # =====================================
        # Game Data
        # =====================================

        self.score = START_SCORE

        self.lives = START_LIVES

        self.game_over = False

        self.level_complete = False

        self.game_won = False
        
        self.level_complete_time = 0

        

        # =====================================
        # Font
        # =====================================

        self.font = pygame.font.SysFont(
            FONT_NAME,
            FONT_SIZE
        )

        self.big_font = pygame.font.SysFont(
            FONT_NAME,
            BIG_FONT_SIZE,
            bold=True
        )

    # =====================================
    # Membuat Mobil
    # =====================================

    def create_cars(self):

        self.cars.empty()

        speed = self.level_manager.get_speed_multiplier()

        self.cars.add(

            # Jalur 1
            Car(
                self.assets.car_red,
                lane=2,
                speed=int(4 * speed),
                direction="right",
                start_x=150
            ),

            # Jalur 2
            Car(
                self.assets.car_blue,
                lane=3,
                speed=int(5 * speed),
                direction="left",
                start_x=550
            ),

            # Jalur 3
            Car(
                self.assets.truck,
                lane=4,
                speed=int(3 * speed),
                direction="right",
                start_x=420
            ),

            # Jalur 4
            Car(
                self.assets.car_red,
                lane=5,
                speed=int(6 * speed),
                direction="left",
                start_x=700
            ),

            # Jalur 5
            Car(
                self.assets.car_blue,
                lane=6,
                speed=int(4 * speed),
                direction="right",
                start_x=80
            ),

            # Jalur 6
            Car(
                self.assets.truck,
                lane=7,
                speed=int(2 * speed),
                direction="left",
                start_x=450
            )

        )

        # =====================================
        # Mobil Tambahan
        # (Muncul ketika level naik)
        # =====================================

        extra = self.level_manager.get_extra_cars()

        for i in range(extra):

            lane = 2 + (i % 6)

            direction = "right"

            if lane % 2 == 1:

                direction = "left"

            self.cars.add(

                Car(

                    self.assets.car_red,

                    lane,

                    int((5 + i) * speed),

                    direction

                )

            )

        # =====================================
        # Cek Finish
        # =====================================

    def check_finish(self):

        # Cek apakah player mencapai garis finish
        if not CollisionManager.check_finish(self.player):
            return

        # Tambah score
        self.score += FINISH_SCORE

        # Tampilkan tulisan LEVEL COMPLETE
        self.level_complete = True
        self.level_complete_time = pygame.time.get_ticks()

        # ================================
        # Cek apakah sudah level terakhir
        # ================================
        if self.level_manager.is_last_level():

            self.game_won = True
            self.game_over = True      # Tambahkan ini
            return

        # ================================
        # Belum level terakhir
        # ================================
        if self.score >= self.level_manager.get_score_target():

            self.level_manager.next_level()
            self.create_cars()

        # Reset posisi player
        self.player.reset()

    # =====================================
    # Update
    # =====================================

    def update(self):

        # -----------------------------
        # Jika Game Over
        # -----------------------------

        if self.game_over:
            return
        
        if self.game_won:
            return

        # -----------------------------
        # Update Player
        # -----------------------------

        self.player.update()

        # -----------------------------
        # Update Mobil
        # -----------------------------

        self.cars.update()

        # -----------------------------
        # Update Power Up
        # -----------------------------

        self.powerup_manager.update()

        # -----------------------------
        # Collision Power Up
        # -----------------------------

        hit = self.powerup_manager.collect(
            self.player
        )

        if hit:

            if hit.type == "shield":

                self.shield_active = True

            elif hit.type == "speed":

                self.speed_active = True

                self.player.move_delay = BOOST_MOVE_DELAY

                self.speed_end_time = (
                    pygame.time.get_ticks()
                    + POWERUP_DURATION
                )

            elif hit.type == "life":

                if self.lives < MAX_LIVES:

                    self.lives += 1

            # Hapus power up yang diambil
            hit.kill()

            # Spawn power up baru
            self.powerup_manager.spawn()

        # -----------------------------
        # Timer Speed Boost
        # -----------------------------

        if self.speed_active:

            if pygame.time.get_ticks() >= self.speed_end_time:

                self.speed_active = False

                self.player.move_delay = NORMAL_MOVE_DELAY

        # -----------------------------
        # Collision Player vs Mobil
        # -----------------------------

        if CollisionManager.check_player_hit(
            self.player,
            self.cars
        ):

            # Jika masih punya shield
            if self.shield_active:

                self.shield_active = False

                self.player.reset()

            else:

                self.lives -= 1

                self.player.reset()

                if self.lives <= 0:

                    self.game_over = True

                    from save_manager import SaveManager

                    SaveManager.save_highscore(self.score)

        # -----------------------------
        # Cek Finish
        # -----------------------------

        self.check_finish()

        # -----------------------------
        # Hilangkan tulisan
        # LEVEL COMPLETE
        # -----------------------------

        if self.level_complete:

            if (
                pygame.time.get_ticks()
                - self.level_complete_time
            ) >= 1000:

                self.level_complete = False
        # =====================================
    # Background
    # =====================================

    def draw_background(self):

        for row in range(ROWS):

            for col in range(COLS):

                x = col * TILE_SIZE
                y = row * TILE_SIZE

                # =============================
                # Finish
                # =============================

                if row == FINISH_ROW:

                    image = self.assets.finish

                # =============================
                # Rumput Atas
                # =============================

                elif row <= TOP_GRASS_ROWS:

                    image = self.assets.grass

                # =============================
                # Rumput Bawah
                # =============================

                elif row >= ROWS - BOTTOM_GRASS_ROWS:

                    image = self.assets.grass

                # =============================
                # Jalan
                # =============================

                else:

                    image = self.assets.road

                self.screen.blit(
                    image,
                    (x, y)
                )

    # =====================================
    # User Interface
    # =====================================

    def draw_ui(self):

        # =============================
        # Nyawa
        # =============================

        for i in range(self.lives):

            self.screen.blit(

                self.assets.heart,

                (
                    10 + (i * 38),
                    10
                )

            )

        # =============================
        # Score
        # =============================

        score_text = self.font.render(

            f"Score : {self.score}",

            True,

            WHITE

        )

        self.screen.blit(

            score_text,

            (10, 50)

        )

        # =============================
        # Level
        # =============================

        level_text = self.font.render(

            f"Level : {self.level_manager.level}",

            True,

            WHITE

        )

        self.screen.blit(

            level_text,

            (10, 85)

        )

        # =============================
        # Target Score
        # =============================

        target_text = self.font.render(

            f"Target : {self.level_manager.get_score_target()}",

            True,

            WHITE

        )

        self.screen.blit(

            target_text,

            (10, 120)

        )

        # =============================
        # Status Shield
        # =============================

        x = SCREEN_WIDTH - 50

        if self.shield_active:

            self.screen.blit(

                self.assets.shield,

                (x, 10)

            )

        # =============================
        # Status Speed
        # =============================

        if self.speed_active:

            self.screen.blit(

                self.assets.speed,

                (x, 50)

            )

        # =============================
        # Level Complete
        # =============================

        if self.level_complete:

            text = self.big_font.render(

                "LEVEL COMPLETE!",

                True,

                GREEN

            )

            rect = text.get_rect(

                center=(

                    SCREEN_WIDTH // 2,

                    SCREEN_HEIGHT // 2

                )

            )

            self.screen.blit(

                text,

                rect

            )

        # =============================
        # Victory
        # =============================

        if self.level_manager.is_last_level():

            if self.score >= self.level_manager.get_score_target():

                text = self.big_font.render(

                    "YOU WIN!",

                    True,

                    YELLOW

                )

                rect = text.get_rect(

                    center=(

                        SCREEN_WIDTH // 2,

                        SCREEN_HEIGHT // 2

                    )

                )

                self.screen.blit(

                    text,

                    rect

                )


    # =====================================
    # Draw Semua Objek
    # =====================================

    def draw(self):

        # Background

        self.draw_background()

        # Mobil

        self.cars.draw(
            self.screen
        )

        # Power Up

        self.powerup_manager.draw(
            self.screen
        )

        # Player

        self.player.draw(
            self.screen
        )

        # UI

        self.draw_ui()