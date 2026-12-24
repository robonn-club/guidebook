"""Lesson 2 exercise: a GPS outage. Fill in the function, then run

    python examples/exercises/check.py 2
"""

import numpy as np


# --8<-- [start:stub]
def kf_step(mean, var, u, z, motion_var, meas_var):
    """Run one step of the Kalman filter: predict, then correct if there is a reading.

    mean, var    the belief before the step
    u            the commanded motion in metres
    z            the GPS reading in metres, or None while the GPS is out
    Return the new (mean, var).
    """
    raise NotImplementedError("write your code here")
# --8<-- [end:stub]
