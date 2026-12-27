from gameparts import Board
from gameparts.exceptions import CellOccupiedError, FieldIndexError


def main():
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
                print(f'Победили {current_player}.')
                break
            if game.is_board_full():
                print('Ничья!')
                break
            current_player = 'O' if current_player == 'X' else 'X'


if __name__ == '__main__':
    main()
