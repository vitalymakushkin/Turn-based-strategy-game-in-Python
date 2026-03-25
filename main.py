# Python 3.11.0
import pygame

WINDOW_WIDTH = 1800
WINDOW_HEIGHT = 1250

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("King's Bounty")

from travel import *
from battle import *

def main():
    global start_game, mode
    
    run = True
    if start_game == 0:
        SET_MAP()
        SET_ARMY()
        terrain_music.play(-1)
        clock = pygame.time.Clock()
        start_game = 1

    while run:     
        window.fill(BLACK)
        if mode == 0:
            DRAW_TRAVEL_VIEW()
        if mode == 1:
            DRAW_BATTLE_VIEW()
        pygame.display.update()
        
        for event in pygame.event.get():
            if mode == 1:
                BATTLE_PRE_SET()
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                if event.key == pygame.K_RETURN:
                    if mode == 0 and TRAVEL_RETURN_KEY() == 1:
                        mode = 1
                        terrain_music.stop()
                        battle_music.play(-1)
                if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                    if mode == 0:
                        TRAVEL_SHIFT_KEY()
                # движение вверх
                if event.key == pygame.K_UP or event.key == pygame.K_KP8:
                    if mode == 0:
                        TRAVEL_MOVE_UP()
                    if mode == 1:
                        BATTLE_MOVE_UP()
                # движение вправо-вверх
                if event.key == pygame.K_KP9:
                    if mode == 0:
                        TRAVEL_MOVE_UP_RIGHT()
                    if mode == 1:
                        BATTLE_MOVE_UP_RIGHT()
                # движение вправо
                if event.key == pygame.K_RIGHT or event.key == pygame.K_KP6:
                    if mode == 0:
                        TRAVEL_MOVE_RIGHT()
                    if mode == 1:
                        BATTLE_MOVE_RIGHT()
                # движение вправо-вниз
                if event.key == pygame.K_KP3:
                    if mode == 0:
                        TRAVEL_MOVE_DOWN_RIGHT()
                    if mode == 1:
                        BATTLE_MOVE_DOWN_RIGHT()
                # движение вниз
                if event.key == pygame.K_DOWN or event.key == pygame.K_KP2:
                    if mode == 0:
                        TRAVEL_MOVE_DOWN()
                    if mode == 1:
                        BATTLE_MOVE_DOWN()
                # движение влево-вниз
                if event.key == pygame.K_KP1:
                    if mode == 0:
                        TRAVEL_MOVE_DOWN_LEFT()
                    if mode == 1:
                        BATTLE_MOVE_DOWN_LEFT()
                # движение влево
                if event.key == pygame.K_LEFT or event.key == pygame.K_KP4:
                    if mode == 0:
                        TRAVEL_MOVE_LEFT()
                    if mode == 1:
                        BATTLE_MOVE_LEFT()
                # движение влево-вверх
                if event.key == pygame.K_KP7:
                    if mode == 0:
                        TRAVEL_MOVE_UP_LEFT()
                    if mode == 1:
                        BATTLE_MOVE_UP_LEFT()

        if mode == 0:            
            clock.tick(60)
        if mode == 1:            
            clock.tick(10)
            TIMER_TICK_BATTLE()
            
    pygame.quit()

if __name__ == "__main__":
    main()
