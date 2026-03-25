# Python 3.11.0
import pygame

WINDOW_WIDTH = 1800
WINDOW_HEIGHT = 1250
STEP_WIDTH = 288
STEP_HEIGHT = 204

BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARKGREEN = (0, 100, 0)
DARKRED = (120, 0, 0)

UNITS = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("King's Bounty")
battle_music = pygame.mixer.Sound("Music/Battle.ogg")
icon = pygame.image.load("Pics1/icon.ico").convert_alpha()
UNITS[0][0] = pygame.image.load("Pics2/cavalry1.png").convert_alpha()
UNITS[0][1] = pygame.image.load("Pics2/cavalry2.png").convert_alpha()
UNITS[0][2] = pygame.image.load("Pics2/cavalry3.png").convert_alpha()
UNITS[0][3] = pygame.image.load("Pics2/cavalry4.png").convert_alpha()
UNITS[1][0] = pygame.image.load("Pics2/warrior1.png").convert_alpha()
UNITS[1][1] = pygame.image.load("Pics2/warrior2.png").convert_alpha()
UNITS[1][2] = pygame.image.load("Pics2/warrior3.png").convert_alpha()
UNITS[1][3] = pygame.image.load("Pics2/warrior4.png").convert_alpha()
UNITS[2][0] = pygame.image.load("Pics2/ghost1.png").convert_alpha()
UNITS[2][1] = pygame.image.load("Pics2/ghost2.png").convert_alpha()
UNITS[2][2] = pygame.image.load("Pics2/ghost3.png").convert_alpha()
UNITS[2][3] = pygame.image.load("Pics2/ghost4.png").convert_alpha()
grass = pygame.image.load("Pics2/grass.png").convert_alpha()
hit = pygame.image.load("Pics2/hit.png").convert_alpha()
label1 = pygame.font.SysFont('Tahoma', 50)
label2 = pygame.font.SysFont('Tahoma', 50)
pygame.display.set_icon(icon)

Unit1 = 'Кавалеристы:'
Unit2 = 'Копейщики:'
Unit3 = 'Призраки:'
Moves1 = 'количество ходов - 1'
Moves2 = 'количество ходов - 2'
Moves3 = 'количество ходов - 3'
Moves4 = 'количество ходов - 4'
Player_Move = 'Ход игрока (управление - стрелки клавиатуры и клавиши NumPad)'
Enemy_Move = 'Ход противника'
Player_win_text = 'Вы выиграли, поздравляем!'
Enemy_win_text = 'Вы проиграли, очень жаль!'
TextEsc = 'Нажмите Escape для выхода из программы'

PLAYER_X = 0
PLAYER_Y = 0
show = 0
unit = 0
move = 0
hit_activated = 0
hitX = 0
hitY = 0
player_turn = 1
enemy_turn = 0
player_win = 0
enemy_win = 0
count = 0
delay = 0
units_killed = 0
UnitX = 0
UnitY = 0
    
# ARMY:
# позиция 0 - тип отряда
# позиция 1 - координата X
# позиция 2 - координата Y
# позиция 3 - количество воинов в отряде
# позиция 4 - здоровье одного воина
# позиция 5 - урон одного воина
# позиция 6 - количество оставшихся ходов
# позиция 7 - максимальное количество ходов

PLAYER_ARMY = [
    [1, 0, 0, 5, 100, 20, 0, 4],
    [2, 0, 1, 10, 20, 5, 0, 2],
    [2, 0, 2, 10, 20, 5, 0, 2],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0]
]

ENEMY_ARMY = [
    [3, 5, 0, 5, 20, 10, 0, 2],
    [3, 5, 1, 5, 20, 10, 0, 2],
    [3, 5, 2, 5, 20, 10, 0, 2],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0]
]

FIELD = [
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0]
]

def Enemy_hits_player(PPX, PPY, EEX, EEY):
    global show, units_killed
    for i in range(0, 5):
        if PLAYER_ARMY[i][1] == PPX and PLAYER_ARMY[i][2] == PPY:
            break
    for j in range(0, 5):
        if ENEMY_ARMY[j][1] == EEX and ENEMY_ARMY[j][2] == EEY:
            break
    ENEMY_ARMY[j][6] = 0
    show = 0
    units_killed = int((ENEMY_ARMY[j][3] * ENEMY_ARMY[j][5] / PLAYER_ARMY[i][4]))

# искусственный интеллект
def AI():
    global player_turn, enemy_turn, hit_activated, hitX, hitY
    finish = 0
    EX = 0
    EY = 0

    #{ 3, 5, 0, 5, 20, 10, 2 }
    #{ 3, 5, 1, 5, 20, 10, 2 }
    #{ 3, 5, 2, 5, 20, 10, 2 }
    #{ 0, 0, 0, 0, 0, 0, 0 }
    #{ 0, 0, 0, 0, 0, 0, 0 }
    
    # вначале выставим переменную enemy_turn в нужное значение
    for i in range (0, 5):
        if ENEMY_ARMY[i][0] != 0 and ENEMY_ARMY[i][6] != 0 and finish == 0:
            enemy_turn = i + 1
            EX = ENEMY_ARMY[i][1]
            EY = ENEMY_ARMY[i][2]
            break
        
    # первый случай - в соседней клетке находится отряд игрока - ударить его
    # сверху 
    if EY > 0 and finish == 0:
        if FIELD[EY - 1][EX] != 0 and FIELD[EY - 1][EX] != 3:
            hit_activated = 1
            hitX = EX
            hitY = EY - 1
            Enemy_hits_player(EX, EY - 1, EX, EY)
            finish = 1
    # сверху справа 
    if EY > 0 and EX < 5 and finish == 0:
        if FIELD[EY - 1][EX + 1] != 0 and FIELD[EY - 1][EX + 1] != 3:
            hit_activated = 1
            hitX = EX + 1
            hitY = EY - 1
            Enemy_hits_player(EX + 1, EY - 1, EX, EY)
            finish = 1
    # справа 
    if EX < 5 and finish == 0:
        if FIELD[EY][EX + 1] != 0 and FIELD[EY][EX + 1] != 3:
            hit_activated = 1
            hitX = EX + 1
            hitY = EY
            Enemy_hits_player(EX + 1, EY, EX, EY)
            finish = 1
    # справа снизу 
    if EY < 4 and EX < 5 and finish == 0:
        if FIELD[EY + 1][EX + 1] != 0 and FIELD[EY + 1][EX + 1] != 3:
            hit_activated = 1
            hitX = EX + 1
            hitY = EY + 1
            Enemy_hits_player(EX + 1, EY + 1, EX, EY)
            finish = 1
    # снизу 
    if EY < 4 and finish == 0:
        if FIELD[EY + 1][EX] != 0 and FIELD[EY + 1][EX] != 3:
            hit_activated = 1
            hitX = EX
            hitY = EY + 1
            Enemy_hits_player(EX, EY + 1, EX, EY)
            finish = 1
    # слева снизу 
    if EY < 4 and EX > 0 and finish == 0:
        if FIELD[EY + 1][EX - 1] != 0 and FIELD[EY + 1][EX - 1] != 3:
            hit_activated = 1
            hitX = EX - 1
            hitY = EY + 1
            Enemy_hits_player(EX - 1, EY + 1, EX, EY)
            finish = 1
    # слева 
    if EX > 0 and finish == 0:
        if FIELD[EY][EX - 1] != 0 and FIELD[EY][EX - 1] != 3:
            hit_activated = 1
            hitX = EX - 1
            hitY = EY
            Enemy_hits_player(EX - 1, EY, EX, EY)
            finish = 1
    # сверху слева
    if EY > 0 and EX > 0 and finish == 0:
        if FIELD[EY - 1][EX - 1] != 0 and FIELD[EY - 1][EX - 1] != 3:
            hit_activated = 1
            hitX = EX - 1
            hitY = EY - 1
            Enemy_hits_player(EX - 1, EY - 1, EX, EY)
            finish = 1
            
    # второй случай - в соседней клетке нет отряда игрока - двигаемся к первому по счету отряду игрока
    for j in range (0, 5):
        if PLAYER_ARMY[j][0] != 0 and finish == 0:
            break
    PLAYER_X = PLAYER_ARMY[i][1]
    PLAYER_Y = PLAYER_ARMY[i][2]
    # отряд игрока где-то сверху, движемся вверх
    if PLAYER_X == EX and PLAYER_Y < EY and FIELD[EY - 1][EX] == 0 and finish == 0:
        FIELD[EY - 1][EX] = ENEMY_ARMY[i][0]
        FIELD[EY][EX] = 0
        ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] - 1
        ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
        if ENEMY_ARMY[i][6] == 0:
            enemy_turn = enemy_turn + 1
        finish = 1
    # отряд игрока где-то сверху справа, движемся вверх-вправо
    if PLAYER_X > EX and PLAYER_Y < EY and FIELD[EY - 1][EX + 1] == 0 and finish == 0:
        FIELD[EY - 1][EX + 1] = ENEMY_ARMY[i][0]
        FIELD[EY][EX] = 0
        ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] + 1
        ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] - 1
        ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
        if ENEMY_ARMY[i][6] == 0:
            enemy_turn = enemy_turn + 1
        finish = 1
    # отряд игрока где-то справа, движемся вправо
    if PLAYER_X > EX and FIELD[EY][EX + 1] == 0 and finish == 0:
        FIELD[EY][EX + 1] = ENEMY_ARMY[i][0]
        FIELD[EY][EX] = 0
        ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] + 1
        ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
        if ENEMY_ARMY[i][6] == 0:
            enemy_turn = enemy_turn + 1
        finish = 1
    # отряд игрока где-то справа снизу, движемся вправо-вниз
    if PLAYER_X > EX and PLAYER_Y > EY and FIELD[EY + 1][EX + 1] == 0 and finish == 0:
        FIELD[EY + 1][EX + 1] = ENEMY_ARMY[i][0]
        FIELD[EY][EX] = 0
        ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] + 1
        ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] + 1
        ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
        if ENEMY_ARMY[i][6] == 0:
            enemy_turn = enemy_turn + 1
        finish = 1
    # отряд игрока где-то снизу, движемся вниз
    if PLAYER_Y > EY and FIELD[EY + 1][EX] == 0 and finish == 0:
        FIELD[EY + 1][EX] = ENEMY_ARMY[i][0]
        FIELD[EY][EX] = 0
        ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] + 1
        ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
        if ENEMY_ARMY[i][6] == 0:
            enemy_turn = enemy_turn + 1
        finish = 1
    # отряд игрока где-то слева снизу, движемся влево-вниз
    if PLAYER_X < EX and PLAYER_Y > EY and FIELD[EY + 1][EX - 1] == 0 and finish == 0:
        FIELD[EY + 1][EX - 1] = ENEMY_ARMY[i][0]
        FIELD[EY][EX] = 0
        ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] - 1
        ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] + 1
        ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
        if ENEMY_ARMY[i][6] == 0:
            enemy_turn = enemy_turn + 1
        finish = 1
    # отряд игрока где-то слева, движемся влево
    if PLAYER_X < EX and FIELD[EY][EX - 1] == 0 and finish == 0:
        FIELD[EY][EX - 1] = ENEMY_ARMY[i][0]
        FIELD[EY][EX] = 0
        ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] - 1
        ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
        if ENEMY_ARMY[i][6] == 0:
            enemy_turn = enemy_turn + 1
        finish = 1
    # отряд игрока где-то сверху слева, движемся вверх-влево
    if PLAYER_X < EX and PLAYER_Y < EY and FIELD[EY - 1][EX - 1] == 0 and finish == 0:
        FIELD[EY - 1][EX - 1] = ENEMY_ARMY[i][0]
        FIELD[EY][EX] = 0
        ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] - 1
        ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] - 1
        ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
        if ENEMY_ARMY[i][6] == 0:
            enemy_turn = enemy_turn + 1
        finish = 1
        
    # третий случай - предыдущие условия не сработали, а ходы еще остались - двигаемся от балды
    # ну то есть проверяем соседние свободные ячейки по часовой стрелке
    # свободна верхняя клетка, движемся вверх
    if EY > 0:
        if FIELD[EY - 1][EX] == 0 and finish == 0:
            FIELD[EY - 1][EX] = ENEMY_ARMY[i][0]
            FIELD[EY][EX] = 0
            ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] - 1
            ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
            if ENEMY_ARMY[i][6] == 0:
                enemy_turn = enemy_turn + 1
            finish = 1
    # свободна верхняя правая клетка, движемся вверх-вправо
    if EX < 5 and EY > 0:
        if FIELD[EY - 1][EX + 1] == 0 and finish == 0:
            FIELD[EY - 1][EX + 1] = ENEMY_ARMY[i][0]
            FIELD[EY][EX] = 0
            ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] + 1
            ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] - 1
            ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
            if ENEMY_ARMY[i][6] == 0:
                enemy_turn = enemy_turn + 1
            finish = 1
    # свободна правая клетка, движемся вправо
    if EX < 5:
        if FIELD[EY][EX + 1] == 0 and finish == 0:
            FIELD[EY][EX + 1] = ENEMY_ARMY[i][0]
            FIELD[EY][EX] = 0
            ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] + 1
            ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
            if ENEMY_ARMY[i][6] == 0:
                enemy_turn = enemy_turn + 1
            finish = 1
    # свободна правая нижняя клетка, движемся вправо-вниз
    if EX < 5 and EY < 4:
        if FIELD[EY + 1][EX + 1] == 0 and finish == 0:
            FIELD[EY + 1][EX + 1] = ENEMY_ARMY[i][0]
            FIELD[EY][EX] = 0
            ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] + 1
            ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] + 1
            ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
            if ENEMY_ARMY[i][6] == 0:
                enemy_turn = enemy_turn + 1
            finish = 1
    # свободна нижняя клетка, движемся вниз
    if EY < 4:
        if FIELD[EY + 1][EX] == 0 and finish == 0:
            FIELD[EY + 1][EX] = ENEMY_ARMY[i][0]
            FIELD[EY][EX] = 0
            ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] + 1
            ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
            if ENEMY_ARMY[i][6] == 0:
                enemy_turn = enemy_turn + 1
            finish = 1
    # свободна левая нижняя клетка, движемся влево-вниз
    if EX > 0 and EY < 4:
        if FIELD[EY + 1][EX - 1] == 0 and finish == 0:
            FIELD[EY + 1][EX - 1] = ENEMY_ARMY[i][0]
            FIELD[EY][EX] = 0
            ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] - 1
            ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] + 1
            ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
            if ENEMY_ARMY[i][6] == 0:
                enemy_turn = enemy_turn + 1
            finish = 1
    # свободна левая клетка, движемся влево
    if EX > 0:
        if FIELD[EY][EX - 1] == 0 and finish == 0:
            FIELD[EY][EX - 1] = ENEMY_ARMY[i][0]
            FIELD[EY][EX] = 0
            ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] - 1
            ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
            if ENEMY_ARMY[i][6] == 0:
                enemy_turn = enemy_turn + 1
            finish = 1
    # свободна верхняя левая клетка, движемся вверх-влево
    if EX > 0 and EY > 0:
        if FIELD[EY - 1][EX - 1] == 0 and finish == 0:
            FIELD[EY - 1][EX - 1] = ENEMY_ARMY[i][0]
            FIELD[EY][EX] = 0
            ENEMY_ARMY[i][1] = ENEMY_ARMY[i][1] - 1
            ENEMY_ARMY[i][2] = ENEMY_ARMY[i][2] - 1
            ENEMY_ARMY[i][6] = ENEMY_ARMY[i][6] - 1
            if ENEMY_ARMY[i][6] == 0:
                enemy_turn = enemy_turn + 1
            finish = 1
            
    # если армия противника израсходовала все свои ходы
    if ENEMY_ARMY[0][6] == 0:
        if ENEMY_ARMY[1][6] == 0:
            if ENEMY_ARMY[2][6] == 0:
                if ENEMY_ARMY[3][6] == 0:
                    if ENEMY_ARMY[4][6] == 0:
                        for i in range (0, 5):
                            if PLAYER_ARMY[i][0] != 0:
                                break
                        player_turn = i + 1
                        enemy_turn = 0
                        show = 0
                        PLAYER_ARMY[0][6] = PLAYER_ARMY[0][7]
                        PLAYER_ARMY[1][6] = PLAYER_ARMY[1][7]
                        PLAYER_ARMY[2][6] = PLAYER_ARMY[2][7]
                        PLAYER_ARMY[3][6] = PLAYER_ARMY[3][7]
                        PLAYER_ARMY[4][6] = PLAYER_ARMY[4][7]

def Player_hits_enemy(PPX, PPY, EEX, EEY):
    global player_turn, show, units_killed
    for i in range(0, 5):
        if PLAYER_ARMY[i][1] == PPX and PLAYER_ARMY[i][2] == PPY:
            break
    for j in range(0, 5):
        if ENEMY_ARMY[j][1] == EEX and ENEMY_ARMY[j][2] == EEY:
            break
    PLAYER_ARMY[i][6] = 0
    player_turn = player_turn + 1
    show = 0
    units_killed = int((PLAYER_ARMY[i][3] * PLAYER_ARMY[i][5] / ENEMY_ARMY[j][4]))
    
def DRAW_BATTLE_VIEW():
    global unit, UnitX, UnitY
    
    window.fill(GREEN)
    UnitX = 0
    UnitY = 0

    unit = FIELD[PLAYER_Y][PLAYER_X]
    for i in range(0, 6):
        for j in range(0, 5):
            window.blit(grass, (i * STEP_WIDTH, j * STEP_HEIGHT))
            
    # рисуем армию игрока
    for i in range(0, 5):
        if PLAYER_ARMY[i][0] != 0:
            unit = PLAYER_ARMY[i][0]
            UnitX = PLAYER_ARMY[i][1]
            UnitY = PLAYER_ARMY[i][2]
            
            if i == player_turn - 1:
                window.blit(UNITS[unit - 1][show], (UnitX * STEP_WIDTH, UnitY * STEP_HEIGHT))            
            if i != player_turn - 1:
                window.blit(UNITS[unit - 1][0], (UnitX * STEP_WIDTH, UnitY * STEP_HEIGHT))
                
            text1 = label1.render(str(PLAYER_ARMY[i][3]), True, 'White')
            
            if PLAYER_ARMY[i][3] < 10:
                pygame.draw.rect(window, 'Black', ((UnitX + 1) * STEP_WIDTH - 40, (UnitY + 1) * STEP_HEIGHT - 55, 38, 55))
                window.blit(text1, ((UnitX + 1) * STEP_WIDTH - 35, (UnitY + 1) * STEP_HEIGHT - 60))

            if PLAYER_ARMY[i][3] >= 10:
                pygame.draw.rect(window, 'Black', ((UnitX + 1) * STEP_WIDTH - 67, (UnitY + 1) * STEP_HEIGHT - 55, 65, 55))
                window.blit(text1, ((UnitX + 1) * STEP_WIDTH - 63, (UnitY + 1) * STEP_HEIGHT - 60))

    # рисуем армию противника
    for i in range(0, 5):
        if ENEMY_ARMY[i][0] != 0:
            unit = ENEMY_ARMY[i][0]
            UnitX = ENEMY_ARMY[i][1]
            UnitY = ENEMY_ARMY[i][2]
            
            if i == enemy_turn - 1:
                window.blit(UNITS[unit - 1][show], (UnitX * STEP_WIDTH, UnitY * STEP_HEIGHT))            
            if i != enemy_turn - 1:
                window.blit(UNITS[unit - 1][0], (UnitX * STEP_WIDTH, UnitY * STEP_HEIGHT))
                
            text1 = label1.render(str(ENEMY_ARMY[i][3]), True, 'White')
            
            if ENEMY_ARMY[i][3] < 10:
                pygame.draw.rect(window, 'Black', ((UnitX + 1) * STEP_WIDTH - 40, (UnitY + 1) * STEP_HEIGHT - 55, 38, 55))
                window.blit(text1, ((UnitX + 1) * STEP_WIDTH - 35, (UnitY + 1) * STEP_HEIGHT - 60))

            if ENEMY_ARMY[i][3] >= 10:
                pygame.draw.rect(window, 'Black', ((UnitX + 1) * STEP_WIDTH - 67, (UnitY + 1) * STEP_HEIGHT - 55, 65, 55))
                window.blit(text1, ((UnitX + 1) * STEP_WIDTH - 63, (UnitY + 1) * STEP_HEIGHT - 60))

    if enemy_turn == 0:
        text1 = label1.render(Player_Move, True, DARKGREEN)
        window.blit(text1, (20, 1040))
        text1 = label1.render(TextEsc, True, BLACK)
        window.blit(text1, (20, 1160))
    if enemy_turn > 0:
        text1 = label1.render(Enemy_Move, True, DARKRED)
        window.blit(text1, (20, 1040))
        text1 = label1.render(TextEsc, True, BLACK)
        window.blit(text1, (20, 1160))
        
    if hit_activated == 0 and player_win == 0 and enemy_win == 0:
        if player_turn == 1:
            text1 = label1.render(Unit1, True, DARKGREEN)
            window.blit(text1, (20, 1100))
        if player_turn > 1:
            text1 = label1.render(Unit2, True, DARKGREEN)
            window.blit(text1, (20, 1100))
        if PLAYER_ARMY[player_turn - 1][6] == 1:
            text1 = label1.render(Moves1, True, DARKGREEN)
            window.blit(text1, (350, 1100))
        if PLAYER_ARMY[player_turn - 1][6] == 2:
            text1 = label1.render(Moves2, True, DARKGREEN)
            window.blit(text1, (350, 1100))
        if PLAYER_ARMY[player_turn - 1][6] == 3:
            text1 = label1.render(Moves3, True, DARKGREEN)
            window.blit(text1, (350, 1100))
        if PLAYER_ARMY[player_turn - 1][6] == 4:
            text1 = label1.render(Moves4, True, DARKGREEN)
            window.blit(text1, (350, 1100))

        if enemy_turn > 0:
            text1 = label1.render(Unit3, True, DARKRED)
            window.blit(text1, (20, 1100))
        if ENEMY_ARMY[enemy_turn - 1][6] == 1:
            text1 = label1.render(Moves1, True, DARKRED)
            window.blit(text1, (350, 1100))
        if ENEMY_ARMY[enemy_turn - 1][6] == 2:
            text1 = label1.render(Moves2, True, DARKRED)
            window.blit(text1, (350, 1100))

    if hit_activated == 0 and player_win == 1:
        text1 = label1.render(Player_win_text, True, DARKGREEN)
        window.blit(text1, (20, 1100))
            
    if hit_activated == 0 and enemy_win == 1:
        text1 = label1.render(Enemy_win_text, True, DARKRED)
        window.blit(text1, (20, 1100))
            
    if hit_activated == 1:
        window.blit(hit, (hitX * STEP_WIDTH, hitY * STEP_HEIGHT))
	
def TIMER_TICK_BATTLE():
    global show, hit_activated, player_turn, enemy_turn, delay, player_win, enemy_win
    
    if hit_activated == 0:
        if show < 4 and player_win == 0 and enemy_win == 0:
            show = show + 1
        if show == 4 and player_win == 0 and enemy_win == 0:
            show = 0
        if player_win == 1 or enemy_win == 1:
            show = 0
        if player_turn > 0:
            if PLAYER_ARMY[player_turn - 1][0] == 0:
                player_turn = 0
                for i in range (0, 5):
                    if ENEMY_ARMY[i][0] != 0:
                        break
                enemy_turn = i + 1
                show = 0
                ENEMY_ARMY[0][6] = ENEMY_ARMY[0][7]
                ENEMY_ARMY[1][6] = ENEMY_ARMY[1][7]
                ENEMY_ARMY[2][6] = ENEMY_ARMY[2][7]
                ENEMY_ARMY[3][6] = ENEMY_ARMY[3][7]
                ENEMY_ARMY[4][6] = ENEMY_ARMY[4][7]
        if enemy_turn > 0 and delay < 15:
            delay = delay + 1
        if enemy_turn > 0 and delay == 15:
            AI()
            delay = 0

    if hit_activated == 1:
        if delay < 15:
            delay = delay + 1
        if delay == 15:
            delay = 0
            hit_activated = 0
            if player_turn > 0:
                for i in range (0, 5):
                    if ENEMY_ARMY[i][1] == hitX and ENEMY_ARMY[i][2] == hitY:
                        break
                ENEMY_ARMY[i][3] = ENEMY_ARMY[i][3] - units_killed
                if ENEMY_ARMY[i][3] <= 0:
                    FIELD[hitY][hitX] = 0
                    ENEMY_ARMY[i][0] = 0
                    ENEMY_ARMY[i][1] = 0
                    ENEMY_ARMY[i][2] = 0
                    ENEMY_ARMY[i][3] = 0
                    ENEMY_ARMY[i][4] = 0
                    ENEMY_ARMY[i][5] = 0
                    ENEMY_ARMY[i][6] = 0
                    ENEMY_ARMY[i][7] = 0
                show = 0
            if enemy_turn > 0:
                for i in range (0, 5):
                    if PLAYER_ARMY[i][1] == hitX and PLAYER_ARMY[i][2] == hitY:
                        break
                PLAYER_ARMY[i][3] = PLAYER_ARMY[i][3] - units_killed
                if PLAYER_ARMY[i][3] <= 0:
                    FIELD[hitY][hitX] = 0
                    PLAYER_ARMY[i][0] = 0
                    PLAYER_ARMY[i][1] = 0
                    PLAYER_ARMY[i][2] = 0
                    PLAYER_ARMY[i][3] = 0
                    PLAYER_ARMY[i][4] = 0
                    PLAYER_ARMY[i][5] = 0
                    PLAYER_ARMY[i][6] = 0
                    PLAYER_ARMY[i][7] = 0
                show = 0
                enemy_turn = enemy_turn + 1
                
            # армия игрока разбита
            if PLAYER_ARMY[0][0] == 0:
                if PLAYER_ARMY[1][0] == 0:
                    if PLAYER_ARMY[2][0] == 0:
                        if PLAYER_ARMY[3][0] == 0:
                            if PLAYER_ARMY[4][0] == 0:
                                enemy_win = 1
                                
	    # армия противника разбита
            if ENEMY_ARMY[0][0] == 0:
                if ENEMY_ARMY[1][0] == 0:
                    if ENEMY_ARMY[2][0] == 0:
                        if ENEMY_ARMY[3][0] == 0:
                            if ENEMY_ARMY[4][0] == 0:
                                player_win = 1

def SET_ARMY():
    for i in range(0, 5):
        if PLAYER_ARMY[i][0] != 0:
            FIELD[PLAYER_ARMY[i][2]][PLAYER_ARMY[i][1]] = PLAYER_ARMY[i][0]
        if ENEMY_ARMY[i][0] != 0:
            FIELD[ENEMY_ARMY[i][2]][ENEMY_ARMY[i][1]] = ENEMY_ARMY[i][0]
        PLAYER_ARMY[i][6] = PLAYER_ARMY[i][7]
        ENEMY_ARMY[i][6] = ENEMY_ARMY[i][7]

def BATTLE_MOVE_UP():
    global player_turn, hit_activated, hitX, hitY
    if UnitY > 0 and player_win == 0 and enemy_win == 0:
        if FIELD[UnitY - 1][UnitX] == 0:
            FIELD[UnitY - 1][UnitX] = PLAYER_ARMY[player_turn - 1][0]
            FIELD[UnitY][UnitX] = 0
            PLAYER_ARMY[player_turn - 1][2] = PLAYER_ARMY[player_turn - 1][2] - 1
            PLAYER_ARMY[player_turn - 1][6] = PLAYER_ARMY[player_turn - 1][6] - 1
            if PLAYER_ARMY[player_turn - 1][6] == 0:
                player_turn = player_turn + 1
    if FIELD[UnitY - 1][UnitX] == 3 and hit_activated == 0 and delay == 0:
        hit_activated = 1
        hitX = UnitX
        hitY = UnitY - 1
        Player_hits_enemy(UnitX, UnitY, UnitX, UnitY - 1)

def BATTLE_MOVE_UP_RIGHT():
    global player_turn, hit_activated, hitX, hitY
    if UnitX < 5 and UnitY > 0 and player_win == 0 and enemy_win == 0:
        if FIELD[UnitY - 1][UnitX + 1] == 0:
            FIELD[UnitY - 1][UnitX + 1] = PLAYER_ARMY[player_turn - 1][0]
            FIELD[UnitY][UnitX] = 0
            PLAYER_ARMY[player_turn - 1][1] = PLAYER_ARMY[player_turn - 1][1] + 1
            PLAYER_ARMY[player_turn - 1][2] = PLAYER_ARMY[player_turn - 1][2] - 1
            PLAYER_ARMY[player_turn - 1][6] = PLAYER_ARMY[player_turn - 1][6] - 1
            if PLAYER_ARMY[player_turn - 1][6] == 0:
                player_turn = player_turn + 1
    if FIELD[UnitY - 1][UnitX + 1] == 3 and hit_activated == 0 and delay == 0:
        hit_activated = 1
        hitX = UnitX + 1
        hitY = UnitY - 1
        Player_hits_enemy(UnitX, UnitY, UnitX + 1, UnitY - 1)
                        
def BATTLE_MOVE_RIGHT():
    global player_turn, hit_activated, hitX, hitY
    if UnitX < 5 and player_win == 0 and enemy_win == 0:
        if FIELD[UnitY][UnitX + 1] == 0:
            FIELD[UnitY][UnitX + 1] = PLAYER_ARMY[player_turn - 1][0]
            FIELD[UnitY][UnitX] = 0
            PLAYER_ARMY[player_turn - 1][1] = PLAYER_ARMY[player_turn - 1][1] + 1
            PLAYER_ARMY[player_turn - 1][6] = PLAYER_ARMY[player_turn - 1][6] - 1
            if PLAYER_ARMY[player_turn - 1][6] == 0:
                player_turn = player_turn + 1
    if FIELD[UnitY][UnitX + 1] == 3 and hit_activated == 0 and delay == 0:
        hit_activated = 1
        hitX = UnitX + 1
        hitY = UnitY
        Player_hits_enemy(UnitX, UnitY, UnitX + 1, UnitY)
        
def BATTLE_MOVE_DOWN_RIGHT():
    global player_turn, hit_activated, hitX, hitY
    if UnitX < 5 and UnitY < 4 and player_win == 0 and enemy_win == 0:
        if FIELD[UnitY + 1][UnitX + 1] == 0:
            FIELD[UnitY + 1][UnitX + 1] = PLAYER_ARMY[player_turn - 1][0]
            FIELD[UnitY][UnitX] = 0
            PLAYER_ARMY[player_turn - 1][1] = PLAYER_ARMY[player_turn - 1][1] + 1
            PLAYER_ARMY[player_turn - 1][2] = PLAYER_ARMY[player_turn - 1][2] + 1
            PLAYER_ARMY[player_turn - 1][6] = PLAYER_ARMY[player_turn - 1][6] - 1
            if PLAYER_ARMY[player_turn - 1][6] == 0:
                player_turn = player_turn + 1
    if FIELD[UnitY + 1][UnitX + 1] == 3 and hit_activated == 0 and delay == 0:
        hit_activated = 1
        hitX = UnitX + 1
        hitY = UnitY + 1
        Player_hits_enemy(UnitX, UnitY, UnitX + 1, UnitY + 1)
                        
def BATTLE_MOVE_DOWN():
    global player_turn, hit_activated, hitX, hitY
    if UnitY < 4 and player_win == 0 and enemy_win == 0:
        if FIELD[UnitY + 1][UnitX] == 0:
            FIELD[UnitY + 1][UnitX] = PLAYER_ARMY[player_turn - 1][0]
            FIELD[UnitY][UnitX] = 0
            PLAYER_ARMY[player_turn - 1][2] = PLAYER_ARMY[player_turn - 1][2] + 1
            PLAYER_ARMY[player_turn - 1][6] = PLAYER_ARMY[player_turn - 1][6] - 1
            if PLAYER_ARMY[player_turn - 1][6] == 0:
                player_turn = player_turn + 1
    if FIELD[UnitY + 1][UnitX] == 3 and hit_activated == 0 and delay == 0:
        hit_activated = 1
        hitX = UnitX
        hitY = UnitY + 1
        Player_hits_enemy(UnitX, UnitY, UnitX, UnitY + 1)
                        
def BATTLE_MOVE_DOWN_LEFT():
    global player_turn, hit_activated, hitX, hitY
    if UnitX > 0 and UnitY < 4 and player_win == 0 and enemy_win == 0:
        if FIELD[UnitY + 1][UnitX - 1] == 0:
            FIELD[UnitY + 1][UnitX - 1] = PLAYER_ARMY[player_turn - 1][0]
            FIELD[UnitY][UnitX] = 0
            PLAYER_ARMY[player_turn - 1][1] = PLAYER_ARMY[player_turn - 1][1] - 1
            PLAYER_ARMY[player_turn - 1][2] = PLAYER_ARMY[player_turn - 1][2] + 1
            PLAYER_ARMY[player_turn - 1][6] = PLAYER_ARMY[player_turn - 1][6] - 1
            if PLAYER_ARMY[player_turn - 1][6] == 0:
                player_turn = player_turn + 1
    if FIELD[UnitY + 1][UnitX - 1] == 3 and hit_activated == 0 and delay == 0:
        hit_activated = 1
        hitX = UnitX - 1
        hitY = UnitY + 1
        Player_hits_enemy(UnitX, UnitY, UnitX - 1, UnitY + 1)
        
def BATTLE_MOVE_LEFT():
    global player_turn, hit_activated, hitX, hitY
    if UnitX > 0 and player_win == 0 and enemy_win == 0:
        if FIELD[UnitY][UnitX - 1] == 0:
            FIELD[UnitY][UnitX - 1] = PLAYER_ARMY[player_turn - 1][0]
            FIELD[UnitY][UnitX] = 0
            PLAYER_ARMY[player_turn - 1][1] = PLAYER_ARMY[player_turn - 1][1] - 1
            PLAYER_ARMY[player_turn - 1][6] = PLAYER_ARMY[player_turn - 1][6] - 1
            if PLAYER_ARMY[player_turn - 1][6] == 0:
                player_turn = player_turn + 1
    if FIELD[UnitY][UnitX - 1] == 3 and hit_activated == 0 and delay == 0:
        hit_activated = 1
        hitX = UnitX - 1
        hitY = UnitY
        Player_hits_enemy(UnitX, UnitY, UnitX - 1, UnitY)
                        
def BATTLE_MOVE_UP_LEFT():
    global player_turn, hit_activated, hitX, hitY
    if UnitX > 0 and UnitY > 0 and player_win == 0 and enemy_win == 0:
        if FIELD[UnitY - 1][UnitX - 1] == 0:
            FIELD[UnitY - 1][UnitX - 1] = PLAYER_ARMY[player_turn - 1][0]
            FIELD[UnitY][UnitX] = 0
            PLAYER_ARMY[player_turn - 1][1] = PLAYER_ARMY[player_turn - 1][1] - 1
            PLAYER_ARMY[player_turn - 1][2] = PLAYER_ARMY[player_turn - 1][2] - 1
            PLAYER_ARMY[player_turn - 1][6] = PLAYER_ARMY[player_turn - 1][6] - 1
            if PLAYER_ARMY[player_turn - 1][6] == 0:
                player_turn = player_turn + 1
    if FIELD[UnitY - 1][UnitX - 1] == 3 and hit_activated == 0 and delay == 0:
        hit_activated = 1
        hitX = UnitX - 1
        hitY = UnitY - 1
        Player_hits_enemy(UnitX, UnitY, UnitX - 1, UnitY - 1)

def BATTLE_PAUSE():
    global player_turn
    PLAYER_ARMY[player_turn - 1][6] = 0
    player_turn = player_turn + 1

def BATTLE_PRE_SET():
    global UnitX, UnitY
    UnitX = PLAYER_ARMY[player_turn - 1][1]
    UnitY = PLAYER_ARMY[player_turn - 1][2]
