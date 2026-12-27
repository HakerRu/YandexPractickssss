class Board:
    """Игровое поле."""

    field_size = 3

    def __init__(self):
        self.board = [[' '] * self.field_size for _ in range(self.field_size)]

    def make_move(self, row, col, player):
        self.board[row][col] = player

    def display(self):
        for row in self.board:
            print('|'.join(row))
            print('-' * (2 * self.field_size - 1))

    def __str__(self):
        return f'Объект игрового поля размером {self.field_size}x{self.field_size}'
