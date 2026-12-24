"""Lesson 1 exercise: a second sensor. Fill in the function, then run

    python examples/exercises/check.py 1
"""

import numpy as np


# --8<-- [start:stub]
def update_two_sensors(belief, hallway, z1, z2, p1, p2):
    """Correct the belief with one reading from each of two sensors.

    belief    probability of each cell (sums to 1)
    hallway   1 for a door cell, 0 for a wall cell
    z1, z2    what each sensor reports: 1 = door, 0 = wall
    p1, p2    how often each sensor is right, such as 0.9 and 0.7
    Return the new belief. It must sum to 1.
    """
    raise NotImplementedError("write your code here")
# --8<-- [end:stub]
