"""Lesson 5: occupancy grid mapping."""

import numpy as np

import bayes_filter_1d as bf
import occupancy_grid as og
from plan_and_follow import RADIUS, clearance


def test_worked_example_matches_lesson():
    l, p = og.worked_example()
    np.testing.assert_allclose(l, [0.85, 1.69, 1.29], atol=0.005)
    np.testing.assert_allclose(p, [0.70, 0.84, 0.78], atol=0.005)


def test_log_odds_update_is_the_bayes_filter_of_lesson_1():
    # Two "cells": state 0 = occupied, state 1 = free. A hit is a reading that is right 70 % of
    # the time, a beam passing through one that is right 60 % of the time.
    belief = np.array([0.5, 0.5])
    states = np.array([1, 0])
    for z, p_correct in ((1, 0.7), (1, 0.7), (0, 0.6)):
        belief = bf.update(belief, states, z, p_correct)
    assert np.isclose(belief[0], og.worked_example()[1][-1])


def test_probability_inverts_log_odds():
    p = np.array([0.01, 0.4, 0.5, 0.99])
    np.testing.assert_allclose(og.probability(og.log_odds(p)), p)


def test_scan_measures_the_walls():
    pose = np.array([2.5, 2.5, 0.0])  # 2.25 m from the left wall's face, looking right
    distances = og.scan(pose, og.ROOM, np.random.default_rng(0))
    behind = distances[np.argmin(np.abs(og.BEAMS + np.pi))]
    assert abs(behind - 2.25) < 4 * og.RANGE_STD
    assert distances.max() <= og.MAX_RANGE


def test_beam_that_hits_nothing_marks_no_obstacle():
    grid = np.zeros((40, 40))
    og.update_map(grid, np.array([5.0, 5.0, 0.0]), np.full(og.BEAMS.size, og.MAX_RANGE))
    assert grid.min() < 0 and grid.max() == 0


def test_the_drive_stays_clear_of_obstacles():
    assert clearance(og.tour()) > RADIUS


def test_good_poses_give_a_good_map_and_drift_ruins_it():
    poses = og.tour()
    good, bad = [], []
    for seed in range(4):
        rng = np.random.default_rng(seed)
        good.append(og.score(og.build_map(poses, poses, rng))[1])
        rng = np.random.default_rng(seed)
        bad.append(og.score(og.build_map(poses, og.drifting(poses, rng), rng))[1])
    assert min(good) > 0.99 and np.mean(bad) < 0.90


def test_script_runs(run_example):
    assert "After 72 scans" in run_example("occupancy_grid.py")
