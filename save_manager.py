"""
=========================================
Chicken Crossing
save_manager.py
-----------------------------------------
Menyimpan dan membaca High Score
=========================================
"""

import os

SAVE_FOLDER = "save"
SAVE_FILE = os.path.join(SAVE_FOLDER, "highscore.txt")


class SaveManager:

    @staticmethod
    def load_highscore():

        if not os.path.exists(SAVE_FOLDER):
            os.makedirs(SAVE_FOLDER)

        if not os.path.exists(SAVE_FILE):

            with open(SAVE_FILE, "w") as file:
                file.write("0")

            return 0

        try:

            with open(SAVE_FILE, "r") as file:
                return int(file.read())

        except:

            return 0

    @staticmethod
    def save_highscore(score):

        high = SaveManager.load_highscore()

        if score > high:

            with open(SAVE_FILE, "w") as file:

                file.write(str(score))