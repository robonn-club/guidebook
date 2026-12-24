"""Check your solution to a lesson's exercise.

    python examples/exercises/check.py 1    # checks examples/exercises/lesson_1.py

Each check calls your function with a few inputs. It prints "Correct", or a hint about the
first thing that is wrong.
"""

import argparse
import importlib
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
for folder in (HERE.parent, HERE):  # so that lesson files find the examples and each other
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))

import bayes_filter_1d as bf  # noqa: E402
import ekf_localization as ekf  # noqa: E402
import kalman_filter_1d as kf  # noqa: E402
import occupancy_grid as og  # noqa: E402
import particle_filter as pf  # noqa: E402
import plan_and_follow as plan  # noqa: E402


class Wrong(Exception):
    """The answer is wrong. The message is a hint for the learner."""


def expect(condition, hint):
    if not condition:
        raise Wrong(hint)


def numbers(value, shape, what):
    """Return value as a float array, or explain why it is not one of the right shape."""
    try:
        array = np.asarray(value, dtype=float)
    except (TypeError, ValueError):
        raise Wrong(f"Return {what}; got {value!r}.") from None
    expect(array.shape == shape, f"Return {what} with shape {shape}; got shape {array.shape}.")
    expect(np.all(np.isfinite(array)), "The result contains nan or infinity.")
    return array


def check_1(update_two_sensors):
    belief = np.full(bf.HALLWAY.size, 1 / bf.HALLWAY.size)
    call = lambda b, *args: numbers(update_two_sensors(b.copy(), bf.HALLWAY, *args),
                                    belief.shape, "one probability per cell")
    door_door = call(belief, 1, 1, 0.9, 0.7)
    expect(np.isclose(door_door.sum(), 1), "The belief must sum to 1. Did you normalize?")
    expect(not np.allclose(door_door, bf.update(belief, bf.HALLWAY, 1, 0.9)),
           "The second reading changes nothing. Use both z1 and z2.")
    ratio = door_door[2] / door_door[0]  # cell 2 is a door, cell 0 a wall
    expect(np.isclose(ratio, 21),
           f"After two 'door' readings, a door cell should be 9 x 7/3 = 21 times as likely as a "
           f"wall cell. Yours is {ratio:.1f} times as likely.")
    uneven = np.arange(1.0, belief.size + 1)
    uneven /= uneven.sum()
    mixed = call(uneven, 1, 0, 0.9, 0.7)
    right = bf.update(bf.update(uneven, bf.HALLWAY, 1, 0.9), bf.HALLWAY, 0, 0.7)
    expect(np.allclose(mixed, right),
           "Wrong when the sensors disagree or the belief starts uneven. Multiply the old belief "
           "by both likelihoods, each with its own reading and its own p.")
    return "Two readings are two corrections, and their order does not matter."


def check_2(kf_step):
    q, r = 0.2**2, 2.0**2
    call = lambda *args: numbers(kf_step(*args), (2,), "the pair (mean, var)")
    mean, var = call(10.0, 0.25, 1.0, 12.0, q, r)
    right = kf.update(*kf.predict(10.0, 0.25, 1.0, q), 12.0, r)
    expect(np.allclose((mean, var), right),
           f"With a GPS reading, expected mean {right[0]:.3f} and variance {right[1]:.3f}; got "
           f"{mean:.3f} and {var:.3f}. Predict first, then update.")
    try:
        mean, var = call(10.0, 0.25, 1.0, None, q, r)
    except TypeError:
        raise Wrong("Your function fails when z is None. Skip the update in that case.") from None
    expect(np.isclose(mean, 11.0), "Without GPS the robot still moves: the mean must grow by u.")
    expect(var > 0.25, "Without GPS the variance must grow: the wheels keep slipping.")
    expect(np.isclose(var, 0.25 + q), f"Without GPS, expected variance {0.25 + q:.2f}; got {var:.2f}.")
    mean, var = call(10.0, 0.25, 1.0, 0.0, q, r)
    expect(np.allclose((mean, var), kf.update(11.0, 0.25 + q, 0.0, r)),
           "A reading of z = 0.0 is a real reading. Test for it with `z is None`, not `not z`.")
    mean, var = 0.0, kf.steady_state_variance(q, r)
    before = np.sqrt(var)
    for _ in range(20):
        mean, var = call(mean, var, 1.0, None, q, r)
    during = np.sqrt(var)
    for _ in range(20):
        mean, var = call(mean, var, 1.0, mean + 1.0, q, r)
    return (f"Std before the outage {before:.2f} m, after 20 steps without GPS {during:.2f} m, "
            f"20 steps later {np.sqrt(var):.2f} m.")


def check_3(bearing_jacobian):
    rng = np.random.default_rng(0)
    for _ in range(20):
        x = np.array([*rng.uniform(-5, 5, 2), rng.uniform(-np.pi, np.pi)])
        landmark = rng.uniform(6, 15, 2)
        H = numbers(bearing_jacobian(x.copy(), landmark.copy()), (1, 3), "an array")
        bearing = lambda s: ekf.measurement_model(s, landmark)[1:]
        right = ekf.numerical_jacobian(bearing, x, angle_rows=(0,))
        expect(np.isclose(H[0, 2], -1),
               "The last entry is wrong. If the robot turns left by 1 rad, the bearing falls by 1 rad.")
        expect(not np.allclose(H[0, :2], -right[0, :2], atol=1e-6),
               "The signs of the first two entries are flipped. Remember that dx = mx - x "
               "shrinks when x grows.")
        expect(np.allclose(H, right, atol=1e-6),
               f"The numerical Jacobian gives {np.round(right, 4)}, yours is {np.round(H, 4)}.")
    return "Your Jacobian matches the numerical one at 20 random poses."


def check_4(inject_random_particles):
    n = 1000
    start = np.tile([[1.0], [2.0], [0.5]], n)
    given = start.copy()
    out = numbers(inject_random_particles(given, 0.01, np.random.default_rng(0)),
                  (3, n), "all the particles")
    expect(np.array_equal(given, start), "Your function changed its input. Work on particles.copy().")
    new = np.any(out != start, axis=0)
    expect(new.sum() == 10, f"1 % of {n} particles is 10, but {new.sum()} changed.")
    many = numbers(inject_random_particles(start.copy(), 0.5, np.random.default_rng(1)),
                   (3, n), "all the particles")
    fresh = many[:, np.any(many != start, axis=0)]
    expect(fresh.shape[1] == 500, f"50 % of {n} particles is 500, but {fresh.shape[1]} changed.")
    (xmin, xmax), (ymin, ymax) = pf.ARENA
    expect(np.all((fresh[0] >= xmin) & (fresh[0] <= xmax) & (fresh[1] >= ymin) & (fresh[1] <= ymax)),
           "Some new particles lie outside the arena. Use uniform_particles.")
    expect(np.ptp(fresh[0]) > 0.8 * (xmax - xmin) and np.ptp(fresh[1]) > 0.8 * (ymax - ymin)
           and np.ptp(fresh[2]) > 0.8 * 2 * np.pi,
           "The new particles should cover the whole arena and all headings, not one spot.")
    return "10 of 1,000 particles now watch for a kidnapped robot."


def check_5(update_cell):
    call = lambda *args: float(numbers(update_cell(*args), (), "one number"))
    expect(np.isclose(call(0.0, True, 3.5), og.L_OCC), "One hit on an unknown cell should give L_OCC.")
    expect(np.isclose(call(0.0, False, 3.5), og.L_FREE),
           "One beam through an unknown cell should give L_FREE.")
    expect(np.isclose(call(1.0, True, 3.5), 1.0 + og.L_OCC),
           "Add the evidence to the old log-odds; do not replace it.")
    expect(call(3.4, True, 3.5) <= 3.5, "The result went above +limit.")
    expect(call(-3.4, False, 3.5) >= -3.5, "The result went below -limit.")
    expect(np.isclose(call(3.5, False, 3.5), 3.5 + og.L_FREE),
           "A cell at the limit must still react to evidence against it.")
    beams = {}
    for limit in (3.5, np.inf):
        l = 0.0
        for _ in range(100):               # a door stays closed for 100 beams ...
            l = call(l, True, limit)
        beams[limit] = 0
        while l > 0:                       # ... then it opens
            l = call(l, False, limit)
            beams[limit] += 1
    return (f"After 100 hits, the cell turns free after {beams[3.5]} beams with the limit, "
            f"and after {beams[np.inf]} without it.")


def check_6(octile_distance):
    call = lambda a, b: float(numbers(octile_distance(a, b), (), "one number"))
    expect(np.isclose(call((0, 0), (5, 0)), 5), "Five cells straight ahead should cost 5.")
    expect(np.isclose(call((0, 0), (3, 3)), 3 * np.sqrt(2)), "Three diagonal steps should cost 4.24.")
    expect(np.isclose(call((0, 0), (5, 2)), 3 + 2 * np.sqrt(2)),
           "From (0, 0) to (5, 2) takes 2 diagonal and 3 straight steps, so 5.83.")
    expect(np.isclose(call((5, 2), (0, 0)), 3 + 2 * np.sqrt(2)),
           "The way back should cost the same. Use absolute differences.")
    expect(np.isclose(call((0, 0), (2, 5)), 3 + 2 * np.sqrt(2)),
           "Wrong when the goal is further in y than in x.")
    blocked = plan.inflate(og.ROOM, plan.RADIUS)
    start, goal = (tuple(map(int, og.to_cell(p))) for p in (plan.START, plan.GOAL))
    _, before = plan.astar(blocked, start, goal)
    _, after = plan.astar(blocked, start, goal, octile_distance)
    return (f"A* expands {len(after)} cells with your heuristic instead of {len(before)}, "
            f"and the path is just as short.")


CHECKS = {1: ("update_two_sensors", check_1), 2: ("kf_step", check_2),
          3: ("bearing_jacobian", check_3), 4: ("inject_random_particles", check_4),
          5: ("update_cell", check_5), 6: ("octile_distance", check_6)}


def check(lesson, function=None):
    """Check a function, by default the one in lesson_<n>.py. Return True if it is correct."""
    name, run = CHECKS[lesson]
    if function is None:
        function = getattr(importlib.import_module(f"lesson_{lesson}"), name)
    try:
        message = run(function)
    except NotImplementedError:
        print(f"Not started yet: write {name} first.")
    except Wrong as hint:
        print(f"Not yet: {hint}")
    else:
        print(f"Correct! {message}")
        return True
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("lesson", type=int, choices=CHECKS, help="number of the lesson")
    sys.exit(0 if check(parser.parse_args().lesson) else 1)


if __name__ == "__main__":
    main()
