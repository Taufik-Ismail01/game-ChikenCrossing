"""
=========================================
Chicken Crossing
menu.py
-----------------------------------------
Main Menu + How To Play + High Score
=========================================
"""

import pygame

from settings import *
from save_manager import SaveManager


class Menu:

    def __init__(self, screen, assets):

        self.screen = screen
        self.assets = assets

        self.title_font = pygame.font.SysFont(
            "Arial",
            60,
            bold=True
        )

        self.font = pygame.font.SysFont(
            "Arial",
            34,
            bold=True
        )

        self.small = pygame.font.SysFont(
            "Arial",
            24
        )

        self.options = [
            "START GAME",
            "HOW TO PLAY",
            "HIGH SCORE",
            "EXIT"
        ]

        self.selected = 0

        # ==================================
        # Halaman
        # ==================================

        self.page = "menu"

        self.highscore = SaveManager.load_highscore()

    # =======================================
    # Update
    # =======================================

    def update(self, event):

        if event.type != pygame.KEYDOWN:
            return None

        # -------------------------------
        # Main Menu
        # -------------------------------

        if self.page == "menu":

            if event.key == pygame.K_UP:

                self.selected -= 1

                if self.selected < 0:
                    self.selected = len(self.options)-1

            elif event.key == pygame.K_DOWN:

                self.selected += 1

                if self.selected >= len(self.options):
                    self.selected = 0

            elif event.key == pygame.K_RETURN:

                choose = self.options[self.selected]

                if choose == "HOW TO PLAY":

                    self.page = "how"

                    return None

                elif choose == "HIGH SCORE":

                    self.page = "score"

                    return None

                else:

                    return choose

        # -------------------------------
        # Halaman HOW / SCORE
        # -------------------------------

        else:

            if event.key == pygame.K_ESCAPE:

                self.page = "menu"

        return None

    # =======================================
    # Draw
    # =======================================

    def draw(self):

        self.screen.fill((30,30,30))

        if self.page == "menu":

            self.draw_menu()

        elif self.page == "how":

            self.draw_how()

        elif self.page == "score":

            self.draw_score()

    # =======================================
    # Main Menu
    # =======================================

    def draw_menu(self):

        logo = self.assets.logo.get_rect(
            center=(SCREEN_WIDTH//2,100)
        )

        self.screen.blit(
            self.assets.logo,
            logo
        )

        title = self.title_font.render(
            "Chicken Crossing",
            True,
            WHITE
        )

        self.screen.blit(
            title,
            title.get_rect(
                center=(SCREEN_WIDTH//2,190)
            )
        )

        y = 300

        for i, item in enumerate(self.options):

            color = WHITE

            if i == self.selected:

                color = GREEN

            text = self.font.render(
                item,
                True,
                color
            )

            self.screen.blit(
                text,
                text.get_rect(
                    center=(SCREEN_WIDTH//2,y)
                )
            )

            y += 60

    # =======================================
    # How To Play
    # =======================================

    def draw_how(self):

        title = self.title_font.render(
            "HOW TO PLAY",
            True,
            WHITE
        )

        self.screen.blit(
            title,
            (180,60)
        )

        lines = [

            "Arrow Up    : Move Up",
            "Arrow Down  : Move Down",
            "Arrow Left  : Move Left",
            "Arrow Right : Move Right",
            "",
            "Avoid all vehicles.",
            "",
            "Collect Power Ups:",
            "Heart  = Extra Life",
            "Shield = Protection",
            "Speed  = Speed Boost",
            "",
            "Reach the FINISH line.",
            "",
            "ESC = Back"

        ]

        y = 170

        for line in lines:

            txt = self.small.render(
                line,
                True,
                WHITE
            )

            self.screen.blit(
                txt,
                (120,y)
            )

            y += 35

    # =======================================
    # High Score
    # =======================================

    def draw_score(self):

        self.highscore = SaveManager.load_highscore()

        title = self.title_font.render(
            "HIGH SCORE",
            True,
            WHITE
        )

        self.screen.blit(
            title,
            (170,90)
        )

        score = self.font.render(
            str(self.highscore),
            True,
            GREEN
        )

        self.screen.blit(
            score,
            score.get_rect(
                center=(SCREEN_WIDTH//2,250)
            )
        )

        info = self.small.render(
            "ESC = Back",
            True,
            WHITE
        )

        self.screen.blit(
            info,
            info.get_rect(
                center=(SCREEN_WIDTH//2,500)
            )
        )