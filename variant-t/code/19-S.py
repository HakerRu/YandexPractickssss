import sys


def report(train_size, test_size, truth, prediction):
    if test_size < 1 or len(truth) != test_size or len(prediction) != test_size:
        raise ValueError("Проверь количество меток")
    correct = sum(real == predicted for real, predicted in zip(truth, prediction))
    share = 100 * correct / test_size
    return [
        f"Размер обучающего набора: {train_size}",
        f"Проверено наблюдений: {test_size}",
        f"Совпали метки: {correct}/{test_size} ({share:.1f}%)",
    ]


if __name__ == "__main__":
    n, m = map(int, sys.stdin.readline().split())
    labels = sys.stdin.readline().split()
    predicted = sys.stdin.readline().split()
    result_lines = report(n, m, labels, predicted)
    print("\n".join(result_lines))
