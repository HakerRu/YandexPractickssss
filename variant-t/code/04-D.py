import sys
from statistics import median


def quantile(sorted_values, p):
    rank = (len(sorted_values) - 1) * p
    i = int(rank)
    frac = rank - i
    if frac == 0:
        return sorted_values[i]
    return sorted_values[i] + frac * (sorted_values[i + 1] - sorted_values[i])


def clean(values):
    center = median(x for x in values if x is not None)
    filled = [center if x is None else x for x in values]
    ordered = sorted(filled)
    q1 = quantile(ordered, 0.25)
    q3 = quantile(ordered, 0.75)
    span = q3 - q1
    low, high = q1 - 1.5 * span, q3 + 1.5 * span
    return [x if low <= x <= high else center for x in filled]


def main():
    read = sys.stdin.readline
    n = int(read())
    ids, speeds, rates = [], [], []
    for _ in range(n):
        vehicle_id, speed, rate = read().split()
        ids.append(vehicle_id)
        speeds.append(None if speed == 'NA' else float(speed))
        rates.append(None if rate == 'NA' else float(rate))
    for key, speed, rate in zip(ids, clean(speeds), clean(rates)):
        print(f'{key} {speed:.3f} {rate:.3f}')


if __name__ == '__main__':
    main()
