import numpy as np

XMIN, XMAX = -0.04, 18.0
YMIN, YMAX = -0.02, 13.0


def boundfunction(x):
    return XMIN <= x[0] <= XMAX and YMIN <= x[1] <= YMAX


def walldirection(x, v):
    if x[0] < XMIN:
        return np.array((1.0, 0.0))     # left wall
    if x[0] > XMAX:
        return np.array((-1.0, 0.0))    # right wall
    if x[1] < YMIN:
        return np.array((0.0, 1.0))     # top wall
    return np.array((0.0, -1.0))        # bottom wall