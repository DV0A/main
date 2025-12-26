from random import randint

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


class GameObject:
    """Базовый класс для наследования."""

    def __init__(self, position=None, body_color=None):
        """Инициализирует игровой объект."""
        if position is None:
            self.position = ((SCREEN_WIDTH // 2), (SCREEN_HEIGHT // 2))
        else:
            self.position = position
        self.body_color = body_color

    def draw(self, surface):
        """Отрисовывает объект на поверхности."""
        pass


class Apple(GameObject):
    """Класс яблока."""

    def __init__(self):
        """Инициализирует яблоко со случайной позицией."""
        x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
        y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        position = (x, y)

        super().__init__(position, APPLE_COLOR)

    def draw(self, surface):
        """Отрисовывает яблоко на поверхности."""
        rect = pg.Rect(
            self.position[0],
            self.position[1],
            GRID_SIZE,
            GRID_SIZE
        )
        pg.draw.rect(surface, self.body_color, rect)
        pg.draw.rect(surface, BORDER_COLOR, rect, 1)

    def randomize_position(self):
        """Устанавливает случайную позицию для яблока."""
        x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
        y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        self.position = (x, y)


class Snake(GameObject):
    """Класс змейки."""

    def __init__(self):
        """Инициализирует змейку с начальной позицией."""
        start_position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        super().__init__(start_position, SNAKE_COLOR)
        self.length = 1
        self.direction = RIGHT
        self.next_direction = None
        self.last = None
        head_rect = pg.Rect(
            start_position[0],
            start_position[1],
            GRID_SIZE,
            GRID_SIZE
        )
        self.body = [head_rect]
        self.positions = [start_position]

    def get_head_position(self):
        """Возвращает позицию головы змейки."""
        return self.body[0].x, self.body[0].y

    def draw(self, surface):
        """Отрисовывает змейку на поверхности."""
        for segment in self.body:
            pg.draw.rect(surface, self.body_color, segment)
            pg.draw.rect(surface, BORDER_COLOR, segment, 1)

    def update_direction(self):
        """Обновляет направление движения змейки."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self, grow=False):
        """Перемещает змейку в заданном направлении."""
        self.update_direction()

        head = self.body[0]
        new_x = head.x + (self.direction[0] * GRID_SIZE)
        new_y = head.y + (self.direction[1] * GRID_SIZE)

        if new_x >= SCREEN_WIDTH:
            new_x = 0
        elif new_x < 0:
            new_x = SCREEN_WIDTH - GRID_SIZE
        if new_y >= SCREEN_HEIGHT:
            new_y = 0
        elif new_y < 0:
            new_y = SCREEN_HEIGHT - GRID_SIZE

        new_head = pg.Rect(new_x, new_y, GRID_SIZE, GRID_SIZE)

        for segment in self.body:
            if new_head.colliderect(segment):
                self.reset()
                return True

        self.body.insert(0, new_head)
        self.positions.insert(0, (new_x, new_y))
        if not grow:
            self.last = self.body.pop()
            self.positions.pop()
        else:
            self.length += 1

    def reset(self):
        """Сбрасывает змейку в начальное состояние."""
        start_position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.body = [pg.Rect(
            start_position[0],
            start_position[1],
            GRID_SIZE,
            GRID_SIZE
        )]
        self.positions = [start_position]
        self.length = 1
        self.direction = RIGHT
        self.next_direction = None


def handle_keys(snake):
    """Обработка нажатий клавиш."""
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            raise SystemExit
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_UP and snake.direction != DOWN:
                snake.next_direction = UP
            elif event.key == pg.K_DOWN and snake.direction != UP:
                snake.next_direction = DOWN
            elif event.key == pg.K_LEFT and snake.direction != RIGHT:
                snake.next_direction = LEFT
            elif event.key == pg.K_RIGHT and snake.direction != LEFT:
                snake.next_direction = RIGHT


def update_game_state(snake, apple):
    """Обновление состояния игры."""
    head_rect = snake.body[0]
    apple_rect = pg.Rect(
        apple.position[0],
        apple.position[1],
        GRID_SIZE,
        GRID_SIZE
    )
    if head_rect.colliderect(apple_rect):
        snake.move(grow=True)
        apple.randomize_position()
    else:
        snake.move(grow=False)


def render(screen, apple, snake):
    """Отрисовка игры."""
    screen.fill(BOARD_BACKGROUND_COLOR)
    apple.draw(screen)
    snake.draw(screen)
    pg.display.flip()


def main():
    """Основная функция игры."""
    pg.init()

    snake = Snake()
    apple = Apple()
    while True:
        # Обработка событий
        handle_keys(snake)
        update_game_state(snake, apple)
        render(screen, apple, snake)
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
