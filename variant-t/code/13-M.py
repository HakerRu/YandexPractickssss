import sys
import numpy as np


def distances(points, prototypes):
    delta = points[:, None, :] - prototypes[None, :, :]
    np.abs(delta, out=delta)
    l1_dist = delta.sum(axis=2)
    return l1_dist


if __name__ == '__main__':
    n, m, d = map(int, sys.stdin.readline().split())
    data = np.fromstring(sys.stdin.read(), sep=' ', dtype=float)
    points = data[:n * d].reshape(n, d)
    prototypes = data[n * d:].reshape(m, d)
    l1_dist = distances(points, prototypes)
    np.savetxt(sys.stdout, l1_dist, fmt='%.6f')
