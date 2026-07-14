"""
=========================================
Chicken Crossing
main.py
-----------------------------------------
Program Utama
=========================================
"""

import sys
import pygame

from settings import *
from asset_loader import AssetLoader
from game import Game
from menu import Menu
from pause_menu import PauseMenu
from victory_menu import VictoryMenu
from gameover_menu import GameOverMenu


# ==========================================
# Inisialisasi
# ==========================================

pygame.init()

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption(GAME_TITLE)

clock = pygame.time.Clock()


# ==========================================
# Load Asset
# ==========================================

assets = AssetLoader()


# ==========================================
# STATE
# ==========================================

STATE_MENU = 0
STATE_GAME = 1
STATE_PAUSE = 2
STATE_VICTORY = 3
STATE_GAMEOVER = 4

state = STATE_MENU


# ==========================================
# Object
# ==========================================

menu = Menu(screen, assets)
game = Game(screen)
pause_menu = PauseMenu(screen)
victory_menu = VictoryMenu(screen)
gameover_menu = GameOverMenu(screen)


# ==========================================
# Game Loop
# ==========================================

running = True

while running:

    # ======================================
    # Event
    # ======================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        # ==================================
        # MENU
        # ==================================

        if state == STATE_MENU:

            result = menu.update(event)

            if result == "START GAME":

                game = Game(screen)

                state = STATE_GAME

            elif result == "EXIT":

                running = False

            elif state == STATE_VICTORY:

                result = victory_menu.update(event)

                if result == "PLAY AGAIN":

                    game = Game(screen)
                    state = STATE_GAME

                elif result == "MAIN MENU":

                    game = Game(screen)
                    state = STATE_MENU

                elif result == "EXIT":

                    running = False

        # ==================================
        # GAME
        # ==================================

        elif state == STATE_GAME:

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    state = STATE_PAUSE

        # ==================================
        # PAUSE
        # ==================================

        elif state == STATE_PAUSE:

            result = pause_menu.update(event)

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    state = STATE_GAME

            if result == "RESUME":

                state = STATE_GAME

            elif result == "RESTART":

                game = Game(screen)

                state = STATE_GAME

            elif result == "MAIN MENU":

                menu.selected = 0

                game = Game(screen)

                state = STATE_MENU

            elif result == "EXIT":

                running = False

            # ==================================
            # VICTORY
            # ==================================

            elif state == STATE_VICTORY:

                result = victory_menu.update(event)

                if result == "PLAY AGAIN":

                    game = Game(screen)

                    state = STATE_GAME

                elif result == "MAIN MENU":

                    menu.selected = 0

                    game = Game(screen)

                    state = STATE_MENU

                elif result == "EXIT":

                    running = False
        # ==================================
        # GAME OVER
        # ==================================

        elif state == STATE_GAMEOVER:

            result = gameover_menu.update(event)

            if result == "PLAY AGAIN":

                game = Game(screen)

                state = STATE_GAME

            elif result == "MAIN MENU":

                menu.selected = 0

                game = Game(screen)

                state = STATE_MENU

            elif result == "EXIT":

                running = False

    # ======================================
    # DRAW
    # ======================================

    if state == STATE_MENU:

        menu.draw()

    elif state == STATE_GAME:

        game.update()

        if game.game_won:

            state = STATE_VICTORY

        elif game.game_over:

            state = STATE_GAMEOVER

        game.draw()

        

    elif state == STATE_PAUSE:

        game.draw()

        pause_menu.draw()

    elif state == STATE_VICTORY:

        # Tetap tampilkan background game
        game.draw()

        # Tampilkan menu kemenangan
        victory_menu.draw(game.score)

    elif state == STATE_GAMEOVER:

        game.draw()

        gameover_menu.draw(game.score)
    
    pygame.display.flip()

    clock.tick(FPS)


pygame.quit()
sys.exit()