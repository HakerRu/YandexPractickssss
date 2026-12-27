import sys

from gameparts import Board
from gameparts.exceptions import CellOccupiedError, FieldIndexError

CELL_SIZE = 160


def save_result(result):
    with open('results.txt', 'a', encoding='utf-8') as file:
        file.write(result + '\n')


def console():
    game = Board()
    game.display()
    current_player = 'X'
    while True:
        try:
            row = int(input('Введите номер строки: '))
            if not 0 <= row < game.field_size:
                raise FieldIndexError
            column = int(input('Введите номер столбца: '))
            if not 0 <= column < game.field_size:
                raise FieldIndexError
            game.make_move(row, column, current_player)
        except CellOccupiedError:
            print('Ячейка занята.')
            print('Введите другие координаты.')
        except FieldIndexError:
            print(f'Введите координаты от 0 до {game.field_size - 1}.')
            print('Пожалуйста, введите значения для строки и столбца заново.')
        except ValueError:
            print('Буквы вводить нельзя. Только числа.')
            print('Пожалуйста, введите значения для строки и столбца заново.')
        else:
            game.display()
            if game.check_win(current_player):
                result = f'Победили {current_player}.'
            elif game.is_board_full():
                result = 'Ничья!'
            else:
                current_player = 'O' if current_player == 'X' else 'X'
                continue
            print(result)
            save_result(result)
            break


def draw_lines(screen):
    import pygame

    size = screen.get_width()
    for pos in range(CELL_SIZE, size, CELL_SIZE):
        pygame.draw.line(screen, 'slategray', (pos, 0), (pos, size), 4)
        pygame.draw.line(screen, 'slategray', (0, pos), (size, pos), 4)


def draw_figures(screen, board):
    import pygame

    for row, cells in enumerate(board):
        for col, mark in enumerate(cells):
            x = col * CELL_SIZE + CELL_SIZE // 2
            y = row * CELL_SIZE + CELL_SIZE // 2
            r = CELL_SIZE // 3
            if mark == 'O':
                pygame.draw.circle(screen, 'gold', (x, y), r, 9)
            elif mark == 'X':
                for dy in (r, -r):
                    pygame.draw.line(screen, 'turquoise', (x-r, y-dy), (x+r, y+dy), 9)


def main():
    import pygame

    pygame.init()
    game = Board()
    size = CELL_SIZE * game.field_size
    screen = pygame.display.set_mode((size, size))
    screen.fill('#172435')
    draw_lines(screen)
    player = 'X'
    result = None
    pygame.display.set_caption('Ход X')
    pygame.display.flip()
    while True:
        event = pygame.event.wait()
        if event.type == pygame.QUIT:
            break
        if result or event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            continue
        x, y = event.pos
        if not screen.get_rect().collidepoint(x, y):
            continue
        try:
            game.make_move(y // CELL_SIZE, x // CELL_SIZE, player)
        except CellOccupiedError:
            continue
        draw_figures(screen, game.board)
        if game.check_win(player):
            result = f'Победили {player}.'
        elif game.is_board_full():
            result = 'Ничья!'
        else:
            player = 'O' if player == 'X' else 'X'
        if result:
            print(result)
            save_result(result)
        pygame.display.set_caption(result or f'Ход {player}')
        pygame.display.flip()
    pygame.quit()


if __name__ == '__main__':
    if '--console' in sys.argv:
        console()
    else:
        main()
