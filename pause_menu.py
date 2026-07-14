"""
=========================================
Chicken Crossing
pause_menu.py
=========================================
"""

import pygame

from settings import *


class PauseMenu:

    def __init__(self, screen):

        self.screen = screen

        self.font = pygame.font.SysFont(
            "Arial",
            34,
            bold=True
        )

        self.title_font = pygame.font.SysFont(
            "Arial",
            60,
            bold=True
        )

        self.options = [
            "RESUME",
            "RESTART",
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

    def draw(self):

        overlay = pygame.Surface(
            (SCREEN_WIDTH, SCREEN_HEIGHT)
        )

        overlay.set_alpha(180)

        overlay.fill((0,0,0))

        self.screen.blit(
            overlay,
            (0,0)
        )

        title = self.title_font.render(
            "PAUSED",
            True,
            WHITE
        )

        self.screen.blit(
            title,
            title.get_rect(
                center=(SCREEN_WIDTH//2,170)
            )
        )

        y = 280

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