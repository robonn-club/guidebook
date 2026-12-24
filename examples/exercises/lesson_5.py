"""Lesson 5 exercise: a map that can change its mind. Fill in the function, then run

    python examples/exercises/check.py 5
"""

import numpy as np

from occupancy_grid import L_FREE, L_OCC


# --8<-- [start:stub]
def update_cell(log_odds, hit, limit):
    """Update the log-odds of one cell with one beam, but never let it get too certain.

    log_odds    the cell's log-odds before the beam
    hit         True if the beam ended in the cell, False if it passed through
    limit       keep the result between -limit and +limit
    Return the new log-odds. L_OCC and L_FREE are the evidence of one beam.
    """
    raise NotImplementedError("write your code here")
# --8<-- [end:stub]
