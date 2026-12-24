"""One solution per exercise. Try the exercise yourself first."""

import numpy as np

from bayes_filter_1d import update as bayes_update
from kalman_filter_1d import predict, update as kf_update
from occupancy_grid import L_FREE, L_OCC
from particle_filter import uniform_particles


# --8<-- [start:lesson_1]
def update_two_sensors(belief, hallway, z1, z2, p1, p2):
    belief = bayes_update(belief, hallway, z1, p1)
    return bayes_update(belief, hallway, z2, p2)
# --8<-- [end:lesson_1]


# --8<-- [start:lesson_2]
def kf_step(mean, var, u, z, motion_var, meas_var):
    mean, var = predict(mean, var, u, motion_var)
    if z is None:            # no reading: the prediction is all we have
        return mean, var
    return kf_update(mean, var, z, meas_var)
# --8<-- [end:lesson_2]


# --8<-- [start:lesson_3]
def bearing_jacobian(x, landmark):
    dx, dy = landmark[0] - x[0], landmark[1] - x[1]
    q = dx**2 + dy**2
    return np.array([[dy / q, -dx / q, -1.0]])  # the second row of the full H
# --8<-- [end:lesson_3]


# --8<-- [start:lesson_4]
def inject_random_particles(particles, fraction, rng):
    n = particles.shape[1]
    k = round(fraction * n)
    chosen = rng.choice(n, size=k, replace=False)
    result = particles.copy()
    result[:, chosen] = uniform_particles(k, rng)
    return result
# --8<-- [end:lesson_4]


# --8<-- [start:lesson_5]
def update_cell(log_odds, hit, limit):
    log_odds += L_OCC if hit else L_FREE
    return np.clip(log_odds, -limit, limit)
# --8<-- [end:lesson_5]


# --8<-- [start:lesson_6]
def octile_distance(a, b):
    dx, dy = abs(a[0] - b[0]), abs(a[1] - b[1])
    diagonal = min(dx, dy)               # go diagonally until level with the goal ...
    straight = max(dx, dy) - diagonal    # ... then straight on
    return np.sqrt(2) * diagonal + straight
# --8<-- [end:lesson_6]
