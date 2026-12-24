"""Lesson 4 exercise: recover from kidnapping. Fill in the function, then run

    python examples/exercises/check.py 4
"""

import numpy as np

from particle_filter import uniform_particles


# --8<-- [start:stub]
def inject_random_particles(particles, fraction, rng):
    """Replace a fraction of the particles with fresh guesses from the whole arena.

    particles    array of shape (3, n), one column per particle
    fraction     share to replace, such as 0.01 for 1 %
    rng          NumPy random generator; uniform_particles(k, rng) gives k new guesses
    Return a new array of the same shape. Leave the input array unchanged.
    """
    raise NotImplementedError("write your code here")
# --8<-- [end:stub]
