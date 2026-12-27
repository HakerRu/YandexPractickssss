from gameparts import Board
from gameparts.exceptions import FieldIndexError


def main():
    game = Board()
    game.display()
    while True:
        try:
            row = int(input('Введите номер строки: '))
            if not 0 <= row < game.field_size:
                raise FieldIndexError
            column = int(input('Введите номер столбца: '))
            if not 0 <= column < game.field_size:
                raise FieldIndexError
        except FieldIndexError:
            print(f'Введите координаты от 0 до {game.field_size - 1}.')
            print('Пожалуйста, введите значения для строки и столбца заново.')
        except ValueError:
            print('Буквы вводить нельзя. Только числа.')
            print('Пожалуйста, введите значения для строки и столбца заново.')
        else:
            break
    game.make_move(row, column, 'X')
    print('Ход сделан!')
    game.display()


if __name__ == '__main__':
    main()
