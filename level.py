"""
=========================================
Chicken Crossing
level.py
-----------------------------------------
Mengatur Level dan Tingkat Kesulitan
=========================================
"""

from settings import *


class LevelManager:

    def __init__(self):

        # =====================================
        # Data Level
        # =====================================

        self.level = START_LEVEL

        self.max_level = MAX_LEVEL

        self.target_score = LEVEL_TARGET_SCORE

    # =====================================
    # Naik Level
    # =====================================

    def next_level(self):

        if self.level < self.max_level:

            self.level += 1

    def is_last_level(self):

        return self.level >= MAX_LEVEL

    # =====================================
    # Reset Level
    # =====================================

    def reset(self):

        self.level = START_LEVEL

    # =====================================
    # Target Score
    # =====================================

    def get_score_target(self):

        """
        Target score yang harus dicapai
        agar naik level.
        """

        return self.level * self.target_score

    # =====================================
    # Kecepatan Mobil
    # =====================================

    def get_speed_multiplier(self):

        """
        Setiap level,
        mobil menjadi lebih cepat.
        """

        return 1 + ((self.level - 1) * 0.25)

    # =====================================
    # Jumlah Mobil Tambahan
    # =====================================

    def get_extra_cars(self):

        """
        Menambah jumlah mobil
        setiap level.
        """

        extra = self.level - 1

        if extra < 0:

            extra = 0

        return extra

    # =====================================
    # Apakah Level Terakhir?
    # =====================================

    def is_last_level(self):

        return self.level >= self.max_level

    # =====================================
    # Apakah Sudah Menang?
    # =====================================

    def game_completed(self, score):

        """
        Game selesai jika:
        - sudah level terakhir
        - score memenuhi target
        """

        return (
            self.is_last_level()
            and score >= self.get_score_target()
        )

    # =====================================
    # Informasi Level
    # =====================================

    def get_level_info(self):

        """
        Mengembalikan seluruh informasi level
        dalam bentuk dictionary.
        """

        return {

            "level": self.level,

            "target_score": self.get_score_target(),

            "speed_multiplier": self.get_speed_multiplier(),

            "extra_cars": self.get_extra_cars(),

            "is_last_level": self.is_last_level()

        }