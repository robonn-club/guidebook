"""Lesson 6: A* and pure pursuit."""

import numpy as np
import pytest

import occupancy_grid as og
import plan_and_follow as pp


@pytest.fixture(scope="module")
def grid():
    poses = og.tour()
    return og.build_map(poses, poses, np.random.default_rng(0))


def test_worked_example_matches_lesson():
    np.testing.assert_allclose(pp.worked_example(), [0.5, 0.4])


def test_small_grid_worked_by_hand():
    blocked = np.array([[0, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]], dtype=bool)
    path, _ = pp.astar(blocked, (0, 1), (3, 1))
    assert len(path) == 6  # up, three to the right, down: no cutting past the corners
    assert np.isclose(sum(np.hypot(*np.subtract(a, b)) for a, b in zip(path, path[1:])), 5.0)


def test_astar_is_as_short_as_dijkstra_on_random_grids():
    rng = np.random.default_rng(0)
    cost = lambda path: sum(np.hypot(*np.subtract(a, b)) for a, b in zip(path, path[1:]))
    solved = 0
    for _ in range(40):
        blocked = rng.random((15, 15)) < 0.25
        blocked[0, 0] = blocked[14, 14] = False
        a, few = pp.astar(blocked, (0, 0), (14, 14))
        d, many = pp.astar(blocked, (0, 0), (14, 14), lambda p, q: 0.0)
        assert (a is None) == (d is None)
        if a is not None:
            solved += 1
            assert np.isclose(cost(a), cost(d)) and len(few) <= len(many)
            assert not any(blocked[y, x] for x, y in a)
    assert solved > 10


def test_unreachable_goal_returns_none():
    blocked = np.zeros((5, 5), dtype=bool)
    blocked[:, 2] = True
    assert pp.astar(blocked, (0, 0), (4, 4))[0] is None


def test_inflation_keeps_the_radius_free():
    blocked = np.zeros((9, 9), dtype=bool)
    blocked[4, 4] = True
    assert pp.inflate(blocked, 0.0).sum() == 1
    assert pp.inflate(blocked, 0.2).sum() == 9
    assert blocked.sum() == 1  # the input is unchanged


def test_robot_arrives_without_collision(grid):
    path, _, _ = pp.plan(grid)
    for seed in range(10):
        track = pp.drive(path, seed=seed)
        assert np.linalg.norm(track[-1, :2] - path[-1]) < 0.15
        assert pp.clearance(track) > pp.RADIUS


def test_script_runs(run_example):
    assert "distance to the goal" in run_example("plan_and_follow.py")
