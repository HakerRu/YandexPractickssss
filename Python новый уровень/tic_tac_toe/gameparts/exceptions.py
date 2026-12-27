class FieldIndexError(IndexError):
    """Координата вне поля."""

    def __init__(self, message='Введено значение за границами игрового поля!'):
        super().__init__(message)


class CellOccupiedError(Exception):
    """Ячейка занята."""

