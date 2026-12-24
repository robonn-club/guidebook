"""The exercise checks must accept the solutions, and reject stubs and typical mistakes with a hint."""

import subprocess
import sys

import numpy as np
import pytest

from conftest import EXAMPLES

sys.path.insert(0, str(EXAMPLES / "exercises"))
import check as checker  # noqa: E402
import solutions  # noqa: E402

import bayes_filter_1d as bf  # noqa: E402
import ekf_localization as ekf  # noqa: E402
import kalman_filter_1d as kf  # noqa: E402
import occupancy_grid as og  # noqa: E402
import particle_filter as pf  # noqa: E402


@pytest.mark.parametrize("lesson", checker.CHECKS)
def test_solution_passes(lesson, capsys):
    name, _ = checker.CHECKS[lesson]
    assert checker.check(lesson, getattr(solutions, name))
    assert capsys.readouterr().out.startswith("Correct!")


@pytest.mark.parametrize("lesson", checker.CHECKS)
def test_unsolved_stub_says_so(lesson):
    run = subprocess.run([sys.executable, "exercises/check.py", str(lesson)], cwd=EXAMPLES,
                         capture_output=True, text=True)
    assert run.returncode == 1 and run.stdout.startswith("Not started yet"), run.stderr


def in_place(particles, fraction, rng):
    k = round(fraction * particles.shape[1])
    particles[:, :k] = pf.uniform_particles(k, rng)
    return particles


def not_normalized(belief, hallway, z1, z2, p1, p2):
    for z, p in ((z1, p1), (z2, p2)):
        belief = belief * np.where(hallway == z, p, 1 - p)
    return belief


MISTAKES = [
    (1, lambda b, h, z1, z2, p1, p2: None, "Return one probability"),
    (1, not_normalized, "normalize"),
    (1, lambda b, h, z1, z2, p1, p2: bf.update(b, h, z1, p1), "second reading"),
    (1, lambda b, h, z1, z2, p1, p2: bf.update(bf.update(b, h, z1, p1), h, z1, p2), "disagree"),
    (2, lambda m, v, u, z, q, r: kf.update(*kf.predict(m, v, u, q), z, r), "z is None"),
    (2, lambda m, v, u, z, q, r: (m, v) if z is None else kf.update(*kf.predict(m, v, u, q), z, r),
     "mean must grow"),
    (2, lambda m, v, u, z, q, r: kf.update(*kf.predict(m, v, u, q), z, r) if z
     else kf.predict(m, v, u, q), "real reading"),
    (3, lambda x, m: ekf.measurement_jacobian(x, m), "shape (1, 3)"),
    (3, lambda x, m: ekf.measurement_jacobian(x, m)[1:] * [-1, -1, 1], "flipped"),
    (3, lambda x, m: ekf.measurement_jacobian(x, m)[1:] * [1, 1, -1], "last entry"),
    (4, in_place, "changed its input"),
    (4, lambda p, f, rng: p.copy(), "but 0 changed"),
    (4, lambda p, f, rng: np.hstack([p[:, :990], np.zeros((3, 10))]), "500"),
    (5, lambda l, hit, limit: og.L_OCC if hit else og.L_FREE, "do not replace"),
    (5, lambda l, hit, limit: l + (og.L_OCC if hit else og.L_FREE), "above +limit"),
    (5, lambda l, hit, limit: min(l + (og.L_OCC if hit else og.L_FREE), limit), "below -limit"),
    (6, lambda a, b: np.hypot(a[0] - b[0], a[1] - b[1]), "5.83"),
    (6, lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1]), "4.24"),
    (6, lambda a, b: abs(a[0] - b[0]) + (np.sqrt(2) - 1) * abs(a[1] - b[1]), "further in y"),
]


@pytest.mark.parametrize("lesson, wrong, hint", MISTAKES)
def test_mistake_gets_a_hint(lesson, wrong, hint, capsys):
    assert not checker.check(lesson, wrong)
    out = capsys.readouterr().out
    assert out.startswith("Not yet") and hint in out, out
