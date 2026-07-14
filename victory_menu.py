"""
=========================================
Chicken Crossing
victory_menu.py
-----------------------------------------
Victory Screen
=========================================
"""

import pygame

from settings import *


class VictoryMenu:

    def __init__(self, screen):

        self.screen = screen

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
            26
        )

        self.options = [
            "PLAY AGAIN",
            "MAIN MENU",
            "EXIT"
        ]

        self.selected = 0

    # =====================================

    def update(self, event):

        if event.type != pygame.KEYDOWN:
            return None

        if event.key == pygame.K_UP:

            self.selected -= 1

            if self.selected < 0:
                self.selected = len(self.options)-1

        elif event.key == pygame.K_DOWN:

            self.selected += 1

            if self.selected >= len(self.options):
                self.selected = 0

        elif event.key == pygame.K_RETURN:

            return self.options[self.selected]

        return None

    # =====================================

    def draw(self, score):

        overlay = pygame.Surface(
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        overlay.set_alpha(190)

        overlay.fill((0,0,0))

        self.screen.blit(
            overlay,
            (0,0)
        )

        # ===============================

        title = self.title_font.render(

            "YOU WIN!",

            True,

            GREEN

        )

        self.screen.blit(

            title,

            title.get_rect(

                center=(SCREEN_WIDTH//2,150)

            )

        )

        # ===============================

        score_text = self.font.render(

            f"Final Score : {score}",

            True,

            WHITE

        )

        self.screen.blit(

            score_text,

            score_text.get_rect(

                center=(SCREEN_WIDTH//2,240)

            )

        )

        # ===============================

        y = 350

        for i, option in enumerate(self.options):

            color = WHITE

            prefix = "   "

            if i == self.selected:

                color = GREEN

                prefix = "▶ "

            text = self.font.render(

                prefix + option,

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

        info = self.small.render(

            "Use ↑ ↓ and ENTER",

            True,

            WHITE

        )

        self.screen.blit(

            info,

            info.get_rect(

                center=(SCREEN_WIDTH//2,560)

            )

        )