import re
import sys
from decimal import Decimal
from statistics import median


NUMBER = re.compile(r'[0-9]+(?: +[0-9]+)*(?:,[0-9]+(?: +[0-9]+)*)?')


def make_lines(rows):
    parsed = []
    for row in rows:
        key, raw = row.rstrip('\r\n').split(';', 1)
        value = None
        if NUMBER.fullmatch(raw):
            x = Decimal(raw.replace(' ', '').replace(',', '.'))
            if x > 0:
                value = x
        parsed.append((key, value))

    center = median(x for _, x in parsed if x is not None)
    return [f'{key};{center if x is None else x:.2f}' for key, x in parsed]


if __name__ == '__main__':
    n = int(sys.stdin.readline())
    result_lines = make_lines(sys.stdin.readline() for _ in range(n))
    print('\n'.join(result_lines))
