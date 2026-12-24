"""Lesson 3 exercise: a camera that measures only the bearing. Fill in the function, then run

    python examples/exercises/check.py 3
"""

import numpy as np


# --8<-- [start:stub]
def bearing_jacobian(x, landmark):
    """Derivative of the bearing to a landmark with respect to the pose.

    x           pose [x, y, theta]
    landmark    position [mx, my]
    The bearing is atan2(my - y, mx - x) - theta.
    Return an array of shape (1, 3): one measurement, three state variables.
    """
    raise NotImplementedError("write your code here")
# --8<-- [end:stub]
