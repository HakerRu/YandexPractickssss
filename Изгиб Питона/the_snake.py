"""Изгиб Питона. Управление стрелками, выход по Escape."""

from random import choice

import pygame

SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
CENTER = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
UP, DOWN, LEFT, RIGHT = (0, -1), (0, 1), (-1, 0), (1, 0)
DIRECTIONS = {pygame.K_UP: UP, pygame.K_DOWN: DOWN,
              pygame.K_LEFT: LEFT, pygame.K_RIGHT: RIGHT}
BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (93, 216, 228)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)
SPEED = 20

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Изгиб Питона')
clock = pygame.time.Clock()


class GameObject:
    """Объект на клетчатом поле."""

    def __init__(self, body_color=None):
        self.position = CENTER
        self.body_color = body_color

    def draw(self):
        """Отрисовать объект в дочернем классе."""
        pass

    def draw_cell(self, position):
        """Закрасить клетку и обвести её границу."""
        rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Apple(GameObject):
    """Яблоко на свободной клетке."""

    def __init__(self, occupied=()):
        super().__init__(APPLE_COLOR)
        self.randomize_position(occupied)

    def randomize_position(self, occupied=()):
        """Выбрать свободную клетку."""
        taken = set(occupied)
        free = [(x, y) for x in range(0, SCREEN_WIDTH, GRID_SIZE)
                for y in range(0, SCREEN_HEIGHT, GRID_SIZE)
                if (x, y) not in taken]
        self.position = choice(free) if free else None

    def draw(self):
        """Нарисовать яблоко."""
        if self.position is not None:
            self.draw_cell(self.position)


class Snake(GameObject):
    """Змейка с головой в начале списка."""

    def __init__(self):
        super().__init__(SNAKE_COLOR)
        self.reset()

    def reset(self):
        """Начать партию в центре поля."""
        self.position = CENTER
        self.positions = [CENTER]
        self.length = 1
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def update_direction(self):
        """Применить поворот перед очередным шагом."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def get_head_position(self):
        """Вернуть координаты головы."""
        return self.positions[0]

    def move(self):
        """Сдвинуть голову с переходом через край поля."""
        x, y = self.get_head_position()
        dx, dy = self.direction
        self.position = ((x + dx * GRID_SIZE) % SCREEN_WIDTH,
                         (y + dy * GRID_SIZE) % SCREEN_HEIGHT)
        self.positions.insert(0, self.position)
        self.last = None
        if len(self.positions) > self.length:
            self.last = self.positions.pop()

    def draw(self):
        """Нарисовать все сегменты."""
        for position in self.positions:
            self.draw_cell(position)


def handle_keys(game_object):
    """Обработать выход и повороты без разворота на месте."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
        ):
            pygame.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN and event.key in DIRECTIONS:
            dx, dy = game_object.direction
            direction = DIRECTIONS[event.key]
            if direction != (-dx, -dy):
                game_object.next_direction = direction


def step(snake, apple):
    """Обновить положение, проверить столкновение и рост."""
    snake.update_direction()
    snake.move()
    head = snake.get_head_position()
    if head in snake.positions[1:]:
        snake.reset()
        apple.randomize_position(snake.positions)
    elif head == apple.position:
        snake.length += 1
        if snake.last is not None:
            snake.positions.append(snake.last)
            snake.last = None
        apple.randomize_position(snake.positions)


def main():
    """Запустить игру."""
    pygame.init()
    snake = Snake()
    apple = Apple(snake.positions)
    while True:
        clock.tick(SPEED)
        handle_keys(snake)
        if apple.position is not None:
            step(snake, apple)
        else:
            pygame.display.set_caption('Победа! Esc для выхода')
        screen.fill(BOARD_BACKGROUND_COLOR)
        snake.draw()
        apple.draw()
        pygame.display.update()


if __name__ == '__main__':
    main()
