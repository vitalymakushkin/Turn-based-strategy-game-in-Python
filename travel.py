# Python 3.11.0
import pygame

WINDOW_WIDTH = 1800
WINDOW_HEIGHT = 1250
STEP_WIDTH = 288
STEP_HEIGHT = 204
SHIFT_X = 10
SHIFT_Y = 10

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
GREY = (150, 150, 150)
YELLOW = (255, 255, 0)
COLOR00 = (0, 255, 0)       # равнина 
COLOR01 = (110, 70, 50)     # скалы
COLOR02 = (0, 100, 0)       # лес
COLOR03 = (0, 0, 150)       # море
COLOR04 = (200, 200, 0)     # пустыня
COLOR05 = (150, 150, 150)   # замок
COLOR06 = (150, 0, 0)       # враги

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("King's Bounty")
font1 = pygame.font.SysFont('Tahoma', 50)
font2 = pygame.font.SysFont('Tahoma', 24)
terrain_music = pygame.mixer.Sound("Music/Terrain.ogg")
sea_music = pygame.mixer.Sound("Music/Sea.ogg")
icon = pygame.image.load("Pics1/icon.ico").convert_alpha()
pygame.display.set_icon(icon)

MAP = [[0 for j in range(70)] for i in range(70)]
MAP1 = [[0 for j in range(70)] for i in range(70)]
CLOUD = [[0 for j in range(70)] for i in range(70)]
MAP_SEGMENTS = [[0 for j in range(4)] for i in range(13)]
MAP_SEGMENTS1 = [0 for i in range(10)]

CASTLE = pygame.image.load("Pics1/castle.jpg").convert_alpha()
GRASS = pygame.image.load("Pics1/grass.png").convert_alpha()
PLAYER = pygame.image.load("Pics1/Knight.png").convert_alpha()
PLAYER.set_colorkey((255, 255, 0))
SHIP = pygame.image.load("Pics1/Ship.png").convert_alpha()
SHIP.set_colorkey((255, 255, 0))
MAP_SEGMENTS[0][0] = pygame.image.load("Pics1/pic11.png").convert_alpha()
MAP_SEGMENTS[0][1] = pygame.image.load("Pics1/pic12.png").convert_alpha()
MAP_SEGMENTS[0][2] = pygame.image.load("Pics1/pic13.png").convert_alpha()
MAP_SEGMENTS[0][3] = pygame.image.load("Pics1/pic14.png").convert_alpha()
MAP_SEGMENTS[1][0] = pygame.image.load("Pics1/pic21.png").convert_alpha()
MAP_SEGMENTS[1][1] = pygame.image.load("Pics1/pic22.png").convert_alpha()
MAP_SEGMENTS[1][2] = pygame.image.load("Pics1/pic23.png").convert_alpha()
MAP_SEGMENTS[1][3] = pygame.image.load("Pics1/pic24.png").convert_alpha()
MAP_SEGMENTS[2][0] = pygame.image.load("Pics1/pic31.png").convert_alpha()
MAP_SEGMENTS[2][1] = pygame.image.load("Pics1/pic32.png").convert_alpha()
MAP_SEGMENTS[2][2] = pygame.image.load("Pics1/pic33.png").convert_alpha()
MAP_SEGMENTS[2][3] = pygame.image.load("Pics1/pic34.png").convert_alpha()
MAP_SEGMENTS[3][0] = pygame.image.load("Pics1/pic41.png").convert_alpha()
MAP_SEGMENTS[3][1] = pygame.image.load("Pics1/pic42.png").convert_alpha()
MAP_SEGMENTS[3][2] = pygame.image.load("Pics1/pic43.png").convert_alpha()
MAP_SEGMENTS[3][3] = pygame.image.load("Pics1/pic44.png").convert_alpha()
MAP_SEGMENTS[4][0] = pygame.image.load("Pics1/pic51.png").convert_alpha()
MAP_SEGMENTS[4][1] = pygame.image.load("Pics1/pic52.png").convert_alpha()
MAP_SEGMENTS[4][2] = pygame.image.load("Pics1/pic53.png").convert_alpha()
MAP_SEGMENTS[4][3] = pygame.image.load("Pics1/pic54.png").convert_alpha()
MAP_SEGMENTS[5][0] = pygame.image.load("Pics1/pic61.png").convert_alpha()
MAP_SEGMENTS[5][1] = pygame.image.load("Pics1/pic62.png").convert_alpha()
MAP_SEGMENTS[5][2] = pygame.image.load("Pics1/pic63.png").convert_alpha()
MAP_SEGMENTS[5][3] = pygame.image.load("Pics1/pic64.png").convert_alpha()
MAP_SEGMENTS[6][0] = pygame.image.load("Pics1/pic71.png").convert_alpha()
MAP_SEGMENTS[6][1] = pygame.image.load("Pics1/pic72.png").convert_alpha()
MAP_SEGMENTS[6][2] = pygame.image.load("Pics1/pic73.png").convert_alpha()
MAP_SEGMENTS[6][3] = pygame.image.load("Pics1/pic74.png").convert_alpha()
MAP_SEGMENTS[7][0] = pygame.image.load("Pics1/pic81.png").convert_alpha()
MAP_SEGMENTS[7][1] = pygame.image.load("Pics1/pic82.png").convert_alpha()
MAP_SEGMENTS[7][2] = pygame.image.load("Pics1/pic83.png").convert_alpha()
MAP_SEGMENTS[7][3] = pygame.image.load("Pics1/pic84.png").convert_alpha()
MAP_SEGMENTS[8][0] = pygame.image.load("Pics1/pic91.png").convert_alpha()
MAP_SEGMENTS[8][1] = pygame.image.load("Pics1/pic92.png").convert_alpha()
MAP_SEGMENTS[8][2] = pygame.image.load("Pics1/pic93.png").convert_alpha()
MAP_SEGMENTS[8][3] = pygame.image.load("Pics1/pic94.png").convert_alpha()
MAP_SEGMENTS[9][0] = pygame.image.load("Pics1/pic101.png").convert_alpha()
MAP_SEGMENTS[9][1] = pygame.image.load("Pics1/pic102.png").convert_alpha()
MAP_SEGMENTS[9][2] = pygame.image.load("Pics1/pic103.png").convert_alpha()
MAP_SEGMENTS[9][3] = pygame.image.load("Pics1/pic104.png").convert_alpha()
MAP_SEGMENTS[10][0] = pygame.image.load("Pics1/pic111.png").convert_alpha()
MAP_SEGMENTS[10][1] = pygame.image.load("Pics1/pic112.png").convert_alpha()
MAP_SEGMENTS[10][2] = pygame.image.load("Pics1/pic113.png").convert_alpha()
MAP_SEGMENTS[10][3] = pygame.image.load("Pics1/pic114.png").convert_alpha()
MAP_SEGMENTS[11][0] = pygame.image.load("Pics1/pic121.png").convert_alpha()
MAP_SEGMENTS[11][1] = pygame.image.load("Pics1/pic122.png").convert_alpha()
MAP_SEGMENTS[11][2] = pygame.image.load("Pics1/pic123.png").convert_alpha()
MAP_SEGMENTS[11][3] = pygame.image.load("Pics1/pic124.png").convert_alpha()
MAP_SEGMENTS[12][0] = pygame.image.load("Pics1/pic131.png").convert_alpha()
MAP_SEGMENTS[12][1] = pygame.image.load("Pics1/pic132.png").convert_alpha()
MAP_SEGMENTS[12][2] = pygame.image.load("Pics1/pic133.png").convert_alpha()
MAP_SEGMENTS[12][3] = pygame.image.load("Pics1/pic134.png").convert_alpha()

MAP_SEGMENTS1[0] = pygame.image.load("Pics1/pic141.png").convert_alpha()
MAP_SEGMENTS1[1] = pygame.image.load("Pics1/pic142.png").convert_alpha()
MAP_SEGMENTS1[2] = pygame.image.load("Pics1/pic143.png").convert_alpha()
MAP_SEGMENTS1[3] = pygame.image.load("Pics1/pic144.png").convert_alpha()
MAP_SEGMENTS1[4] = pygame.image.load("Pics1/pic145.png").convert_alpha()
MAP_SEGMENTS1[5] = pygame.image.load("Pics1/pic146.png").convert_alpha()
MAP_SEGMENTS1[6] = pygame.image.load("Pics1/pic147.png").convert_alpha()
MAP_SEGMENTS1[7] = pygame.image.load("Pics1/pic148.png").convert_alpha()
MAP_SEGMENTS1[8] = pygame.image.load("Pics1/pic149.png").convert_alpha()
MAP_SEGMENTS1[9] = pygame.image.load("Pics1/pic150.png").convert_alpha()

Rules = "Перемещение - стрелки клавиатуры или клавиши NumPad"
Army_info1 = "Вы видите недалеко вражескую армию, которая состоит из призраков."
Army_info2 = "Нажмите Enter, чтобы напасть, или Shift, чтобы отступить."
Castle_info = "Вы видите неприступный замок, нажмите Shift, чтобы уйти."
TextEscape = "Escape - выход из программы"

PX = 7
PY = 64
SX = 7
SY = 65
start_game = 0
mode = 0
board_on_ship = 0
prepare_to_fight = 0
in_castle = 0

def SET_MAP():
    
    # Открываем файл с картой и заполняем массив MAP
    txt = open("Map/map.txt", "r", encoding='utf-8')

    for i in range (0, 70):
        for j in range (0, 70):
            MAP[i][j] = 3
            CLOUD[i][j] = 1
    for i in range (0, 68):
        line = txt.readline()
        for j in range (0, 68):
            # ячейки местности
            if line[j * 3 + 1] == '0' and line[j * 3 + 2] == '0':
                MAP[j + 1][i + 1] = 0
            if line[j * 3 + 1] == '0' and line[j * 3 + 2] == '1':
                MAP[j + 1][i + 1] = 1
            if line[j * 3 + 1] == '0' and line[j * 3 + 2] == '2':
                MAP[j + 1][i + 1] = 2
            if line[j * 3 + 1] == '0' and line[j * 3 + 2] == '3':
                MAP[j + 1][i + 1] = 3
            if line[j * 3 + 1] == '0' and line[j * 3 + 2] == '4':
                MAP[j + 1][i + 1] = 4

            # ячейки замков
            if line[j * 3 + 1] == '1' and line[j * 3 + 2] == '1':
                MAP[j + 1][i + 1] = 11
            if line[j * 3 + 1] == '1' and line[j * 3 + 2] == '2':
                MAP[j + 1][i + 1] = 12
            if line[j * 3 + 1] == '1' and line[j * 3 + 2] == '3':
                MAP[j + 1][i + 1] = 13
            if line[j * 3 + 1] == '1' and line[j * 3 + 2] == '4':
                MAP[j + 1][i + 1] = 14
            if line[j * 3 + 1] == '1' and line[j * 3 + 2] == '5':
                MAP[j + 1][i + 1] = 15
            if line[j * 3 + 1] == '1' and line[j * 3 + 2] == '6':
                MAP[j + 1][i + 1] = 16

            # ячейки, занятые врагами
            if line[j * 3 + 1] == '1' and line[j * 3 + 2] == '9':
                MAP[j + 1][i + 1] = 19
    txt.close()

    # переворачивем карту
    for i in range (0, 70):
        for j in range (0, 70):
            MAP1[j][i] = MAP[i][j]
    for i in range (0, 70):
        for j in range (0, 70):
            MAP[i][j] = MAP1[i][j]

# функция открытия облака неизвестности
def CLEAR_CLOUD():
    CLOUD[PY - 2][PX - 2] = 0
    CLOUD[PY - 2][PX - 1] = 0
    CLOUD[PY - 2][PX] = 0
    CLOUD[PY - 2][PX + 1] = 0
    CLOUD[PY - 2][PX + 2] = 0

    CLOUD[PY - 1][PX - 2] = 0
    CLOUD[PY - 1][PX - 1] = 0
    CLOUD[PY - 1][PX] = 0
    CLOUD[PY - 1][PX + 1] = 0
    CLOUD[PY - 1][PX + 2] = 0

    CLOUD[PY][PX - 2] = 0
    CLOUD[PY][PX - 1] = 0
    CLOUD[PY][PX] = 0
    CLOUD[PY][PX + 1] = 0
    CLOUD[PY][PX + 2] = 0

    CLOUD[PY + 1][PX - 2] = 0
    CLOUD[PY + 1][PX - 1] = 0
    CLOUD[PY + 1][PX] = 0
    CLOUD[PY + 1][PX + 1] = 0
    CLOUD[PY + 1][PX + 2] = 0
    
    CLOUD[PY + 2][PX - 2] = 0
    CLOUD[PY + 2][PX - 1] = 0
    CLOUD[PY + 2][PX] = 0
    CLOUD[PY + 2][PX + 1] = 0
    CLOUD[PY + 2][PX + 2] = 0

def DRAW_MAP():
    global PX, PY
    
    pygame.draw.rect(window, YELLOW, (SHIFT_X, SHIFT_Y, 350, 350))
    for i in range (1, 69):
        for j in range (1, 69):
            if MAP[j][i] == 0:
                COLOR = COLOR00                
            if MAP[j][i] == 1:
                COLOR = COLOR01
            if MAP[j][i] == 2:
                COLOR = COLOR02
            if MAP[j][i] == 3:
                COLOR = COLOR03
            if MAP[j][i] == 4:
                COLOR = COLOR04
            #if MAP[j][i] == 5:
            #    COLOR = COLOR06

            if MAP[j][i] == 11:
                COLOR = COLOR05
            if MAP[j][i] == 12:
                COLOR = COLOR05
            if MAP[j][i] == 13:
                COLOR = COLOR05
            if MAP[j][i] == 14:
                COLOR = COLOR05
            if MAP[j][i] == 15:
                COLOR = COLOR05
            if MAP[j][i] == 16:
                COLOR = COLOR05

            if MAP[j][i] == 19:
                COLOR = COLOR06

            if i == PX and j == PY:
                COLOR = WHITE
            pygame.draw.rect(window, COLOR, (SHIFT_X + i * 5, SHIFT_Y + j * 5, 5, 5))
            
    # закрываем карту облаком неизвестности
    for i in range (1, 69):
        for j in range (1, 69):
            if CLOUD[j][i] == 1:
                pygame.draw.rect(window, BLACK, (SHIFT_X + i * 5, SHIFT_X + j * 5, 5, 5))
            
def DRAW_TRAVEL_VIEW():
    global PX, PY

    # открываем облако неизвестности
    CLEAR_CLOUD()
    # рисуем то, что видит игрок      
    for i in range (PY - 2, PY + 3):
        for j in range (PX - 2, PX + 3):
            Type = MAP[i][j]
            Form = 0
	    
	    # ландшафт (1 - горы, 2 - лес, 3 - море, 4 - пустыня)
            if i > 0 and j > 0 and i < 70 and j < 70:
                if MAP[i + 1][j] != Type and MAP[i - 1][j] == Type and MAP[i][j + 1] == Type and MAP[i][j - 1] != Type:
                    Form = 1
                if MAP[i + 1][j] == Type and MAP[i - 1][j] != Type and MAP[i][j + 1] == Type and MAP[i][j - 1] != Type:
                    Form = 2
                if MAP[i + 1][j] == Type and MAP[i - 1][j] != Type and MAP[i][j + 1] != Type and MAP[i][j - 1] == Type:
                    Form = 3
                if MAP[i + 1][j] != Type and MAP[i - 1][j] == Type and MAP[i][j + 1] != Type and MAP[i][j - 1] == Type:
                    Form = 4
                if MAP[i + 1][j] != Type and MAP[i - 1][j] == Type and MAP[i][j + 1] == Type and MAP[i][j - 1] == Type:
                    Form = 5
                if MAP[i + 1][j] == Type and MAP[i - 1][j] != Type and MAP[i][j + 1] == Type and MAP[i][j - 1] == Type:
                    Form = 6
                if MAP[i + 1][j] == Type and MAP[i - 1][j] == Type and MAP[i][j + 1] == Type and MAP[i][j - 1] != Type:
                    Form = 7
                if MAP[i + 1][j] == Type and MAP[i - 1][j] == Type and MAP[i][j + 1] != Type and MAP[i][j - 1] == Type:
                    Form = 8
                if MAP[i + 1][j - 1] != Type and MAP[i + 1][j] == Type and MAP[i][j - 1] == Type and MAP[i - 1][j] == Type and MAP[i][j + 1] == Type:
                    Form = 9
                if MAP[i - 1][j - 1] != Type and MAP[i + 1][j] == Type and MAP[i][j - 1] == Type and MAP[i - 1][j] == Type and MAP[i][j + 1] == Type:
                    Form = 10
                if MAP[i - 1][j + 1] != Type and MAP[i + 1][j] == Type and MAP[i][j - 1] == Type and MAP[i - 1][j] == Type and MAP[i][j + 1] == Type:
                    Form = 11
                if MAP[i + 1][j + 1] != Type and MAP[i + 1][j] == Type and MAP[i][j - 1] == Type and MAP[i - 1][j] == Type and MAP[i][j + 1] == Type:
                    Form = 12

	    # равнина, замки, города и враги
            if Type == 0:
                if MAP[i - 1][j] != 15:
                    Form = 0
                if MAP[i - 1][j] == 15:
                    Form = 7
            if Type == 5:
                Form = 8
            if Type > 10:
                Form = Type - 10
            if Type == 1 or Type == 2 or Type == 3 or Type == 4:
                window.blit(MAP_SEGMENTS[Form][Type - 1], (SHIFT_X + (j - (PX - 2)) * STEP_WIDTH, SHIFT_Y + (i - (PY - 2)) * STEP_HEIGHT))         
            if Type == 0 or Type == 5 or Type > 10:
                window.blit(MAP_SEGMENTS1[Form], (SHIFT_X + (j - (PX - 2)) * STEP_WIDTH, SHIFT_Y + (i - (PY - 2)) * STEP_HEIGHT))

            if board_on_ship == 0:
                window.blit(PLAYER, (SHIFT_X + 2 * STEP_WIDTH, SHIFT_Y + 2 * STEP_HEIGHT))
            
            if j == SX and i == SY:
                window.blit(SHIP, (SHIFT_X + (j - (PX - 2)) * STEP_WIDTH, SHIFT_Y + (i - (PY - 2)) * STEP_HEIGHT))
                
    # рисуем карту
    DRAW_MAP()

    # столкновение с врагом
    if prepare_to_fight == 1:
        pygame.draw.rect(window, YELLOW, (190, 790, 1120, 220))
        pygame.draw.rect(window, GREY, (200, 800, 1100, 200))
        text2 = font2.render(Army_info1, True, BLACK)
        window.blit(text2, (220, 820))
        text2 = font2.render(Army_info2, True, BLACK)
        window.blit(text2, (220, 850))

    # напишем правила игры
    if in_castle == 0:
        text1 = font1.render(Rules, True, WHITE)
        window.blit(text1, (20, 1040))
        text1 = font1.render(TextEscape, True, WHITE)
        window.blit(text1, (20, 1100))

    # если зашли в замок
    if in_castle == 1:
        window.blit(CASTLE, (0, 0))
        text1 = font1.render(Castle_info, True, WHITE)
        window.blit(text1, (20, 1140))

def PLAY_MUSIC_TERRAIN():
    sea_music.stop()
    terrain_music.play(-1)

def PLAY_MUSIC_SEA():
    terrain_music.stop()
    sea_music.play(-1)

def TRAVEL_MOVE_UP():
    global PX, PY, SX, SY, board_on_ship, prepare_to_fight, in_castle
    finish = 0
    if PY > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX] == 0 or MAP[PY - 1][PX] == 4:
            PY -= 1
            finish = 1
    if PY > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if PY - 1 == SY and PX == SX:
            PY -= 1
            board_on_ship = 1
            PLAY_MUSIC_SEA()
            finish = 1
    if PY > 3 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX] == 3:
            PY -= 1
            SY -= 1
            finish = 1
    if PY > 3 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX] == 0 or MAP[PY - 1][PX] == 4:
            PY -= 1
            board_on_ship = 0
            PLAY_MUSIC_TERRAIN()
            finish = 1
    if PY > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX] == 19:
            prepare_to_fight = 1
            finish = 1
    if PX == 10 and PY == 63 and finish == 0:
        in_castle = 1

def TRAVEL_MOVE_UP_RIGHT():
    global PX, PY, SX, SY, board_on_ship, prepare_to_fight
    finish = 0
    if PX < 66 and PY > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX + 1] == 0 or MAP[PY - 1][PX + 1] == 4:
            PX += 1
            PY -= 1
            finish = 1
    if PX < 66 and PY > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if PY - 1 == SY and PX + 1 == SX:
            PX += 1
            PY -= 1
            board_on_ship = 1
            PLAY_MUSIC_SEA()
            finish = 1
    if PX < 66 and PY > 3 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX + 1] == 3:
            PX += 1
            SX += 1
            PY -= 1
            SY -= 1
            finish = 1
    if PX < 66 and PY > 3 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX + 1] == 0 or MAP[PY - 1][PX + 1] == 4:
            PX += 1
            PY -= 1
            board_on_ship = 0
            PLAY_MUSIC_TERRAIN()
            finish = 1
    if PX < 66 and PY > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX + 1] == 19:
            prepare_to_fight = 1
            finish = 1

def TRAVEL_MOVE_RIGHT():
    global PX, PY, SX, SY, board_on_ship, prepare_to_fight
    finish = 0
    if PX < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY][PX + 1] == 0 or MAP[PY][PX + 1] == 4:
            PX += 1
            finish = 1
    if PX < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if PY == SY and PX + 1 == SX:
            PX += 1
            board_on_ship = 1
            PLAY_MUSIC_SEA()
            finish = 1
    if PX < 66 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY][PX + 1] == 3:
            PX += 1
            SX += 1
            finish = 1
    if PX < 66 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY][PX + 1] == 0 or MAP[PY][PX + 1] == 4:
            PX += 1
            board_on_ship = 0
            PLAY_MUSIC_TERRAIN()
            finish = 1
    if PX < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY][PX + 1] == 19:
            prepare_to_fight = 1
            finish = 1

def TRAVEL_MOVE_DOWN_RIGHT():
    global PX, PY, SX, SY, board_on_ship, prepare_to_fight
    finish = 0
    if PX < 66 and PY < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX + 1] == 0 or MAP[PY + 1][PX + 1] == 4:
            PX += 1
            PY += 1
            finish = 1
    if PX < 66 and PY < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if PY + 1 == SY and PX + 1 == SX:
            PX += 1
            PY += 1
            board_on_ship = 1
            PLAY_MUSIC_SEA()
            finish = 1
    if PX < 66 and PY < 66 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX + 1] == 3:
            PX += 1
            SX += 1
            PY += 1
            SY += 1
            finish = 1
    if PX < 66 and PY < 66 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX + 1] == 0 or MAP[PY + 1][PX + 1] == 4:
            PX += 1
            PY += 1
            board_on_ship = 0
            PLAY_MUSIC_TERRAIN()
            finish = 1
    if PX < 66 and PY < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX + 1] == 19:
            prepare_to_fight = 1
            finish = 1

def TRAVEL_MOVE_DOWN():
    global PX, PY, SX, SY, board_on_ship, prepare_to_fight
    finish = 0
    if PY < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX] == 0 or MAP[PY + 1][PX] == 4:
            PY += 1
            finish = 1
    if PY < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if PY + 1 == SY and PX == SX:
            PY += 1
            board_on_ship = 1
            PLAY_MUSIC_SEA()
            finish = 1
    if PY < 66 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX] == 3:
            PY += 1
            SY += 1
            finish = 1
    if PY < 66 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX] == 0 or MAP[PY + 1][PX] == 4:
            PY += 1
            board_on_ship = 0
            PLAY_MUSIC_TERRAIN()
            finish = 1
    if PY < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX] == 19:
            prepare_to_fight = 1
            finish = 1
            
def TRAVEL_MOVE_DOWN_LEFT():
    global PX, PY, SX, SY, board_on_ship, prepare_to_fight
    finish = 0
    if PX > 3 and PY < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX - 1] == 0 or MAP[PY + 1][PX - 1] == 4:
            PX -= 1
            PY += 1
            finish = 1
    if PX > 3 and PY < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if PY + 1 == SY and PX - 1 == SX:
            PX -= 1
            PY += 1
            board_on_ship = 1
            PLAY_MUSIC_SEA()
            finish = 1
    if PX > 3 and PY < 66 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX - 1] == 3:
            PX -= 1
            SX -= 1
            PY += 1
            SY += 1
            finish = 1
    if PX > 3 and PY < 66 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX - 1] == 0 or MAP[PY + 1][PX - 1] == 4:
            PX -= 1
            PY += 1
            board_on_ship = 0
            PLAY_MUSIC_TERRAIN()
            finish = 1
    if PX > 3 and PY < 66 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY + 1][PX - 1] == 19:
            prepare_to_fight = 1
            finish = 1

def TRAVEL_MOVE_LEFT():
    global PX, PY, SX, SY, board_on_ship, prepare_to_fight
    finish = 0
    if PX > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY][PX - 1] == 0 or MAP[PY][PX - 1] == 4:
            PX -= 1
            finish = 1
    if PX > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if PY == SY and PX - 1 == SX:
            PX -= 1
            board_on_ship = 1
            PLAY_MUSIC_SEA()
            finish = 1
    if PX > 3 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY][PX - 1] == 3:
            PX -= 1
            SX -= 1
            finish = 1
    if PX > 3 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY][PX - 1] == 0 or MAP[PY][PX - 1] == 4:
            PX -= 1
            board_on_ship = 0
            PLAY_MUSIC_TERRAIN()
            finish = 1
    if PX > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY][PX - 1] == 19:
            prepare_to_fight = 1
            finish = 1

def TRAVEL_MOVE_UP_LEFT():
    global PX, PY, SX, SY, board_on_ship, prepare_to_fight
    finish = 0
    if PX > 3 and PY > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX - 1] == 0 or MAP[PY - 1][PX - 1] == 4:
            PX -= 1
            PY -= 1
            finish = 1
    if PX > 3 and PY > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if PY - 1 == SY and PX - 1 == SX:
            PX -= 1
            PY -= 1
            board_on_ship = 1
            PLAY_MUSIC_SEA()
            finish = 1
    if PX > 3 and PY > 3 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX - 1] == 3:
            PX -= 1
            SX -= 1
            PY -= 1
            SY -= 1
            finish = 1
    if PX > 3 and PY > 3 and board_on_ship == 1 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX - 1] == 0 or MAP[PY - 1][PX - 1] == 4:
            PX -= 1
            PY -= 1
            board_on_ship = 0
            PLAY_MUSIC_TERRAIN()
            finish = 1
    if PX > 3 and PY > 3 and board_on_ship == 0 and prepare_to_fight == 0 and finish == 0:
        if MAP[PY - 1][PX - 1] == 19:
            prepare_to_fight = 1
            finish = 1

def TRAVEL_RETURN_KEY():
    if prepare_to_fight == 1:
        return 1

def TRAVEL_SHIFT_KEY():
    global prepare_to_fight, in_castle
    if prepare_to_fight == 1:
        prepare_to_fight = 0
    if in_castle == 1:
        in_castle = 0
