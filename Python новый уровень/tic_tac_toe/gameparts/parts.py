from .exceptions import CellOccupiedError


class Board:
    """Игровое поле."""

    field_size = 3

    def __init__(self):
        self.board = [[' '] * self.field_size for _ in range(self.field_size)]

    def make_move(self, row, col, player):
        if self.board[row][col] != ' ':
            raise CellOccupiedError
        self.board[row][col] = player

    def check_win(self, player):
        n = self.field_size
        lines = self.board + list(zip(*self.board))
        lines.append([self.board[i][i] for i in range(n)])
        lines.append([self.board[i][n - 1 - i] for i in range(n)])
        return any(all(cell == player for cell in line) for line in lines)

    def is_board_full(self):
        return all(' ' not in row for row in self.board)

    def display(self):
        for row in self.board:
            print('|'.join(row))
            print('-' * (2 * self.field_size - 1))

    def __str__(self):
        return f'Объект игрового поля размером {self.field_size}x{self.field_size}'
