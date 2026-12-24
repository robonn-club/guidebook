"""Lesson 5 - What is around me? Mapping a room with an occupancy grid.

    python occupancy_grid.py             # map the room, then map it with bad poses
    python occupancy_grid.py --seed 3    # different sensor noise

A robot drives through two rooms with a lidar that measures the distance to the
nearest obstacle in 120 directions. It knows its own pose (that is the localization
problem of Lessons 1 to 4) but not the rooms. Each cell of the map runs the Bayes
filter of Lesson 1 for one question: is there something here? Only NumPy is required.
"""

import argparse

import numpy as np

from ekf_localization import motion_model

# --8<-- [start:world]
CELL = 0.25  # metres per cell
ROOM = np.array([[c == "#" for c in row] for row in reversed([  # True = obstacle
    "########################################",
    "#..................#...................#",
    "#..................#...................#",
    "#..................#...................#",
    "#....####..........#..........####.....#",
    "#....####..........#..........####.....#",
    "#....####..........#..........####.....#",
    "#......................................#",
    "#......................................#",
    "#......................................#",
    "#......................................#",
    "#......................................#",
    "#..................#...................#",
    "#..................#...................#",
    "#............###...#.....##............#",
    "#............###...#.....##............#",
    "#............###...#.....##............#",
    "#..................#...................#",
    "#..................#...................#",
    "########################################",
])])  # reversed, so that row 0 is the bottom wall and y points up


def to_cell(points):
    """Metres to cell indices. Index a grid as grid[iy, ix]: row first, then column."""
    return np.floor(np.asarray(points) / CELL).astype(int)
# --8<-- [end:world]


# --8<-- [start:scan]
MAX_RANGE = 4.0                                            # metres
BEAMS = np.linspace(-np.pi, np.pi, 120, endpoint=False)    # angles relative to the robot
RANGE_STD = 0.03


def scan(pose, room, rng):
    """Distance to the nearest obstacle along each beam; MAX_RANGE if there is none."""
    r = np.arange(0.0, MAX_RANGE, 0.01)                    # walk along every beam in 1 cm steps
    angles = pose[2] + BEAMS[:, None]
    ix, iy = to_cell([pose[0] + r * np.cos(angles), pose[1] + r * np.sin(angles)])
    ix, iy = np.clip(ix, 0, room.shape[1] - 1), np.clip(iy, 0, room.shape[0] - 1)
    hit = room[iy, ix]
    distance = np.where(hit.any(axis=1), r[hit.argmax(axis=1)], np.inf)
    distance = distance + rng.normal(0.0, RANGE_STD, distance.size)
    return np.minimum(distance, MAX_RANGE)
# --8<-- [end:scan]


# --8<-- [start:logodds]
def log_odds(p):
    return np.log(p / (1 - p))


def probability(l):
    return 1 / (1 + np.exp(-l))


L_OCC = log_odds(0.7)   # a beam ended here: 70 % sure that the cell is occupied
L_FREE = log_odds(0.4)  # a beam passed through: 40 % occupied, so 60 % free
MARGIN = CELL / 4       # a beam stops at the surface; the obstacle is just behind it
# --8<-- [end:logodds]


# --8<-- [start:update]
def update_map(grid, pose, distances):
    """Add the evidence of one scan to a grid of log-odds, in place."""
    for angle, distance in zip(pose[2] + BEAMS, distances):
        direction = np.array([np.cos(angle), np.sin(angle)])
        end = tuple(to_cell(pose[:2] + (distance + MARGIN) * direction))
        r = np.arange(0.0, distance - MARGIN, CELL / 4)
        passed = {tuple(c) for c in to_cell(pose[:2] + r[:, None] * direction)} - {end}
        for ix, iy in passed:
            if inside(grid, ix, iy):
                grid[iy, ix] += L_FREE
        if distance < MAX_RANGE and inside(grid, *end):  # at MAX_RANGE nothing was hit
            grid[end[1], end[0]] += L_OCC


def inside(grid, ix, iy):
    return 0 <= ix < grid.shape[1] and 0 <= iy < grid.shape[0]
# --8<-- [end:update]


# --8<-- [start:drive]
def tour():
    """Poses along a drive through both rooms, one every 0.25 m."""
    corners = np.array([[1.0, 1.0], [2.6, 2.3], [2.6, 4.2], [4.0, 2.6], [6.0, 2.6],
                        [6.8, 4.2], [7.2, 2.7], [9.2, 2.7], [9.2, 0.8], [7.6, 0.8]])
    poses = []
    for a, b in zip(corners[:-1], corners[1:]):
        heading = np.arctan2(*(b - a)[::-1])
        for s in np.arange(0.0, np.linalg.norm(b - a), 0.25):
            poses.append([*(a + s * np.array([np.cos(heading), np.sin(heading)])), heading])
    return np.array(poses)


def drifting(poses, rng, turn_std=np.deg2rad(2)):
    """The same drive as dead reckoning sees it: every step adds a small heading error."""
    believed = [poses[0]]
    for before, after in zip(poses[:-1], poses[1:]):
        turn = after[2] - before[2] + rng.normal(0.0, turn_std)
        turned = motion_model(believed[-1], np.array([0.0, turn]), 1.0)
        step = np.array([np.linalg.norm(after[:2] - before[:2]), 0.0])
        believed.append(motion_model(turned, step, 1.0))
    return np.array(believed)


def build_map(true_poses, believed_poses, rng):
    """Scan from where the robot is; draw the scan where the robot believes it is."""
    grid = np.zeros(ROOM.shape)  # log-odds 0 means p = 0.5: we know nothing yet
    for true_pose, believed_pose in zip(true_poses, believed_poses):
        update_map(grid, believed_pose, scan(true_pose, ROOM, rng))
    return grid
# --8<-- [end:drive]


def score(grid):
    """Share of all cells that are known, and share of the known cells that are right."""
    known = grid != 0
    return known.mean(), np.mean((grid > 0)[known] == ROOM[known])


def worked_example():
    """The cell worked by hand on the lesson page: hit, hit, then a beam passes through."""
    l = np.cumsum([L_OCC, L_OCC, L_FREE])
    return l, probability(l)


def draw(grid):
    """Text picture of a map: # occupied, . free, blank unknown."""
    symbols = np.where(grid > 0, "#", np.where(grid < 0, ".", " "))
    return "\n".join("".join(row).rstrip() for row in symbols[::-1])


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    l, p = worked_example()
    print("Worked example: one cell, three beams")
    for what, li, pi in zip(("hit", "hit", "passed through"), l, p):
        print(f"  {what:15s} log-odds {li:5.2f}   p(occupied) = {pi:.2f}")

    poses = tour()
    grid = build_map(poses[:1], poses[:1], np.random.default_rng(args.seed))
    print("\nAfter 1 scan: {:.0%} of the cells known, {:.1%} of those right".format(*score(grid)))
    print(draw(grid))

    grid = build_map(poses, poses, np.random.default_rng(args.seed))
    print(f"\nAfter {len(poses)} scans: "
          "{:.0%} of the cells known, {:.1%} of those right".format(*score(grid)))
    print(draw(grid))

    rng = np.random.default_rng(args.seed)
    believed = drifting(poses, rng)
    grid = build_map(poses, believed, rng)
    print(f"\nSame drive, but the robot's believed heading drifts (final position error "
          f"{np.linalg.norm(believed[-1, :2] - poses[-1, :2]):.1f} m)")
    print("{:.0%} of the cells known, {:.1%} of those right".format(*score(grid)))
    print(draw(grid))


if __name__ == "__main__":
    main()
