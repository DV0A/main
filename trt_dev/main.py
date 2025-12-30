from random import randint

import pygame as pg
from django.template.defaultfilters import center

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 20

# Настройка игрового окна:
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pg.display.set_caption('Змейка')

# Настройка времени:
clock = pg.time.Clock()

class GameObject:
    def __init__(self, color=None, position=None):
        if position is None:
            center_x = (SCREEN_WIDTH // 2) // GRID_SIZE * GRID_SIZE
            center_y = (SCREEN_HEIGHT // 2) // GRID_SIZE * GRID_SIZE
            position = (center_x, center_y)

        self.position = position
        self.color = color
        self.size = GRID_SIZE

class Aple(GameObject):
    def __init__(self):
