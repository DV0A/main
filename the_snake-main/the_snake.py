from random import choice, randint

import pygame as pg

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


# Тут опишите все классы игры.
class GameObject:
    """Базовый класс для наследования"""

    def __init__(self, body_color=None):
        self.position = ((SCREEN_WIDTH // 2), (SCREEN_HEIGHT // 2))
        self.body_color = body_color

    def draw(self):
        """Заготовка метода для отрисовки"""
        raise NotImplementedError('Не реализованный метод draw')

    def render(self, rect=None, color=BOARD_BACKGROUND_COLOR):
        """Метод отрисовки клетки"""
        pg.draw.rect(screen, color, rect)
        pg.draw.rect(screen, BORDER_COLOR, rect, 1)


class Apple(GameObject):
    """Класс описывающий яблоко и действия с ним"""

    def __init__(self,
                 snake_positions=None,
                 body_color=APPLE_COLOR
                 ):
        super().__init__(body_color)
        self.randomize_position(snake_positions or [])

    def randomize_position(self, snake_positions):
        """Метод для установки случайного положения яблока"""
        while True:
            self.position = ((randint(0, GRID_WIDTH) * GRID_SIZE,
                             randint(0, GRID_HEIGHT) * GRID_SIZE))
            if not (self.position in snake_positions):
                break

    def draw(self):
        """Метод отрисовки яблока"""
        rect = pg.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        self.render(rect, APPLE_COLOR)


class Snake(GameObject):
    """Класс описывающий змейку и её поведение"""

    def __init__(self, body_color=SNAKE_COLOR):
        super().__init__(body_color)
        self.reset()
        self.next_direction = None
        self.body_color = SNAKE_COLOR

    def update_direction(self):
        """Метод обновления направления после нажатия на кнопку"""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Метод движения класса Snake"""
        posX, posY = self.get_head_position()
        dx, dy = self.direction
        self.positions.insert(0,
                              ((posX + dx
                                * GRID_SIZE) % SCREEN_WIDTH,
                               (posY + dy
                                * GRID_SIZE) % SCREEN_HEIGHT))
        if len(self.positions) > self.length:
            self.last = self.positions[-1]
            self.positions.pop()

    def draw(self):
        """Метод отрисовки змейки"""
        rect = pg.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
        self.render(rect, SNAKE_COLOR)

        if self.last:
            last_rect = pg.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pg.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def get_head_position(self):
        """Метод получений позиции головы змейки"""
        return self.positions[0]

    def reset(self):
        """Метод сброса игры"""
        self.length = 1
        self.positions = [self.position]
        self.direction = (choice([-1, 0, 1]), choice([-1, 0, 1]))
        self.last = None


def handle_keys(game_object):
    """Функция обработки действий пользователя"""
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            raise SystemExit
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pg.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pg.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pg.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """Начало игры"""
    pg.init()
    snake = Snake()
    apple = Apple(snake.positions)
    screen.fill(BOARD_BACKGROUND_COLOR)
    while True:
        clock.tick(SPEED)
        handle_keys(snake)
        snake.update_direction()
        snake.move()
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position(snake.positions)
        elif snake.get_head_position() in snake.positions[4:]:
            snake.reset()
            apple.randomize_position(snake.positions)
            screen.fill(BOARD_BACKGROUND_COLOR)
        apple.draw()
        snake.draw()
        pg.display.update()


if __name__ == '__main__':
    main()
