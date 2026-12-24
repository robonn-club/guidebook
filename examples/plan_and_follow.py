"""Lesson 6 - How do I get there? Plan with A* and follow the path.

    python plan_and_follow.py             # plan on the Lesson 5 map and drive
    python plan_and_follow.py --compare   # the experiments quoted in the lesson

The robot has mapped two rooms in Lesson 5. Now it is told to go from one corner to
another. A* finds the shortest path on the map, and a pure pursuit controller steers
along it although the wheels slip and the pose estimate is a little off.
Only NumPy is required.
"""

import argparse
import heapq

import numpy as np

from ekf_localization import motion_model, wrap_angle
from occupancy_grid import CELL, ROOM, build_map, to_cell, tour

RADIUS = 0.2  # the robot is a disc with this radius, in metres
START, GOAL = np.array([1.0, 0.9]), np.array([9.0, 4.4])


# --8<-- [start:inflate]
def inflate(blocked, radius):
    """Also block every cell whose centre is closer than radius to a blocked cell.

    Then the planner may treat the robot as a point.
    """
    result = blocked.copy()
    reach = int(np.ceil(radius / CELL))
    for dy in range(-reach, reach + 1):
        for dx in range(-reach, reach + 1):
            gap = CELL * np.hypot(max(abs(dx) - 0.5, 0), max(abs(dy) - 0.5, 0))
            if gap < radius:  # from the cell's centre to the nearest edge of the blocked cell
                for iy, ix in np.argwhere(blocked):
                    if 0 <= iy + dy < blocked.shape[0] and 0 <= ix + dx < blocked.shape[1]:
                        result[iy + dy, ix + dx] = True
    return result
# --8<-- [end:inflate]


# --8<-- [start:astar]
def straight_line(a, b):
    """Heuristic: no path is shorter than the straight line."""
    return np.hypot(a[0] - b[0], a[1] - b[1])


def astar(blocked, start, goal, heuristic=straight_line):
    """Shortest path between two cells (ix, iy). Returns the path and the cells expanded."""
    g = {start: 0.0}            # cost of the best known way to each cell
    parent = {start: None}
    queue = [(heuristic(start, goal), start)]  # ordered by f = g + h
    expanded = set()
    while queue:
        _, cell = heapq.heappop(queue)
        if cell in expanded:
            continue            # an older, longer way to this cell
        expanded.add(cell)
        if cell == goal:
            path = []
            while cell is not None:
                path.append(cell)
                cell = parent[cell]
            return path[::-1], expanded
        for neighbour, step in neighbours(blocked, cell):
            cost = g[cell] + step
            if cost < g.get(neighbour, np.inf):
                g[neighbour] = cost
                parent[neighbour] = cell
                heapq.heappush(queue, (cost + heuristic(neighbour, goal), neighbour))
    return None, expanded       # the goal cannot be reached
# --8<-- [end:astar]


# --8<-- [start:neighbours]
def neighbours(blocked, cell):
    """The free cells around a cell and the cost to step there, in cells."""
    x, y = cell
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, 1), (-1, -1), (1, -1)):
        nx, ny = x + dx, y + dy
        if not (0 <= nx < blocked.shape[1] and 0 <= ny < blocked.shape[0]) or blocked[ny, nx]:
            continue
        if dx and dy and (blocked[y, nx] or blocked[ny, x]):
            continue            # do not squeeze diagonally past a corner
        yield (nx, ny), np.hypot(dx, dy)
# --8<-- [end:neighbours]


# --8<-- [start:pursuit]
def pure_pursuit(pose, path, lookahead, v):
    """Return [v, omega] that steers toward a point on the path about `lookahead` away."""
    distance = np.linalg.norm(path - pose[:2], axis=1)
    nearest = int(np.argmin(distance))
    ahead = np.flatnonzero(distance[nearest:] >= lookahead)
    target = path[nearest + ahead[0]] if ahead.size else path[-1]
    dx, dy = target - pose[:2]
    alpha = wrap_angle(np.arctan2(dy, dx) - pose[2])  # direction to the target, seen by the robot
    return np.array([v, 2 * v * np.sin(alpha) / np.hypot(dx, dy)])
# --8<-- [end:pursuit]


# --8<-- [start:drive]
def drive(path, lookahead=0.5, v=0.5, dt=0.1, seed=0, max_steps=1000):
    """Follow a path (metres) with slipping wheels and an imperfect pose estimate."""
    rng = np.random.default_rng(seed)
    first = path[min(3, len(path) - 1)] - path[0]
    pose = np.array([*path[0], np.arctan2(first[1], first[0])])
    track = [pose]
    for _ in range(max_steps):
        if np.linalg.norm(pose[:2] - path[-1]) < 0.15:
            break
        estimate = pose + rng.normal(0.0, [0.03, 0.03, 0.02])  # stands in for Lessons 3 and 4
        u = pure_pursuit(estimate, path, lookahead, v)
        u = u + rng.normal(0.0, [0.05, 0.05])                  # the wheels slip
        pose = motion_model(pose, u, dt)
        track.append(pose)
    return np.array(track)
# --8<-- [end:drive]


def plan(grid, radius=RADIUS, start=START, goal=GOAL, heuristic=straight_line):
    """Plan on a log-odds map from Lesson 5. Unknown cells count as blocked."""
    blocked = inflate(grid >= 0, radius)
    cells, expanded = astar(blocked, tuple(map(int, to_cell(start))),
                            tuple(map(int, to_cell(goal))), heuristic)
    path = None if cells is None else (np.array(cells) + 0.5) * CELL  # centres, in metres
    return path, expanded, blocked


def length(points):
    return float(np.sum(np.linalg.norm(np.diff(points[:, :2], axis=0), axis=1)))


def clearance(track):
    """Smallest distance from the robot's centre to an obstacle of the real room."""
    iy, ix = np.nonzero(ROOM)
    low = np.stack([ix, iy], axis=1) * CELL
    gap = np.maximum(np.maximum(low - track[:, None, :2], track[:, None, :2] - low - CELL), 0)
    return float(np.linalg.norm(gap, axis=2).min())


def cross_track(track, path):
    """Mean distance from the driven track to the planned path."""
    dense = np.concatenate([np.linspace(a, b, 20) for a, b in zip(path[:-1], path[1:])])
    return float(np.linalg.norm(track[:, None, :2] - dense, axis=2).min(axis=1).mean())


def worked_example():
    """Pure pursuit by hand: a target 1 m ahead and 0.5 m to the left, at 0.5 m/s."""
    return pure_pursuit(np.zeros(3), np.array([[1.0, 0.5]]), 0.5, 0.5)


def draw(blocked, path, expanded=()):
    symbols = np.where(ROOM, "#", ".").astype(object)
    symbols[blocked & ~ROOM] = "-"
    for x, y in to_cell(path):
        symbols[y, x] = "o"
    for name, point in (("S", path[0]), ("G", path[-1])):
        x, y = to_cell(point)
        symbols[y, x] = name
    return "\n".join("".join(row) for row in symbols[::-1])


def compare(grid, runs=50):
    """The experiments quoted in the lesson."""
    print("Heuristic              cells expanded   path length")
    for name, h in (("none (Dijkstra)", lambda a, b: 0.0), ("straight line", straight_line),
                    ("3 x straight line", lambda a, b: 3 * straight_line(a, b))):
        path, expanded, _ = plan(grid, heuristic=h)
        print(f"  {name:20s} {len(expanded):8d}   {length(path):14.2f} m")

    print(f"\nLook-ahead   distance to path   collisions (out of {runs} runs)")
    path, _, _ = plan(grid)
    for lookahead in (0.1, 0.5, 1.0, 2.0):
        tracks = [drive(path, lookahead, seed=s) for s in range(runs)]
        hits = sum(clearance(t) < RADIUS for t in tracks)
        print(f"  {lookahead:.1f} m   {np.mean([cross_track(t, path) for t in tracks]):12.3f} m "
              f"  {hits:12d}")

    print(f"\nInflation   path length   collisions (out of {runs} runs)")
    for radius in (0.0, RADIUS):
        path, _, _ = plan(grid, radius)
        hits = sum(clearance(drive(path, seed=s)) < RADIUS for s in range(runs))
        print(f"  {radius:.1f} m   {length(path):10.2f} m   {hits:9d}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--compare", action="store_true",
                        help="run the experiments quoted in the lesson")
    args = parser.parse_args()

    poses = tour()
    grid = build_map(poses, poses, np.random.default_rng(0))  # the map from Lesson 5
    if args.compare:
        compare(grid)
        return

    v, omega = worked_example()
    print(f"Worked example: v = {v:.2f} m/s, omega = {omega:.2f} rad/s")
    path, expanded, blocked = plan(grid)
    print(f"\nPlan: {length(path):.2f} m long, found after expanding {len(expanded)} cells")
    print(draw(blocked, path))
    track = drive(path, seed=args.seed)
    print(f"\nDrive: {len(track) - 1} steps, {length(track):.2f} m")
    print(f"  distance to the goal at the end:   {np.linalg.norm(track[-1, :2] - path[-1]):.2f} m")
    print(f"  mean distance to the planned path: {cross_track(track, path):.2f} m")
    print(f"  closest distance to an obstacle:   {clearance(track):.2f} m (robot radius {RADIUS} m)")


if __name__ == "__main__":
    main()
